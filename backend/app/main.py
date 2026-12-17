from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import Optional
from uuid import uuid4

from bson import ObjectId
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel, Field

from .config import settings

client: Optional[AsyncIOMotorClient] = None
db = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global client, db
    client = AsyncIOMotorClient(settings.mongodb_url, serverSelectionTimeoutMS=2500)
    db = client[settings.database_name]
    try:
        await client.admin.command("ping")
        await db.stores.create_index([("location", "2dsphere")])
        await db.products.create_index([("name", "text"), ("brand", "text")])
    except Exception as exc:
        print(f"MongoDB hozircha ulanmagan: {exc}")
    yield
    if client:
        client.close()

app = FastAPI(title="ShopMap API", version="0.1.0", description="Farg‘ona shahri do‘konlari va mahsulotlari API")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "capacitor://localhost", "http://localhost"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

class StoreIn(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    category: str
    category_name: str
    address: str
    lat: float
    lng: float
    phone: Optional[str] = None
    opening_hours: Optional[str] = None
    owner_id: Optional[str] = None

class ProductIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    brand: Optional[str] = None
    price: float = Field(gt=0)
    unit: str = "1 dona"
    store_id: str
    category: str
    image: Optional[str] = None
    stock: bool = True

class ProductStockUpdate(BaseModel):
    stock: bool
    price: Optional[float] = Field(default=None, gt=0)


def serialize(doc):
    if not doc: return None
    doc["id"] = str(doc.pop("_id"))
    return doc

def collection():
    if db is None: raise HTTPException(503, "Ma'lumotlar bazasi sozlanmagan")
    return db

@app.get("/")
async def root():
    return {"name": "ShopMap API", "version": "0.1.0", "docs": "/docs"}

@app.get("/api/health")
async def health():
    mongo = "disconnected"
    if client:
        try:
            await client.admin.command("ping"); mongo = "connected"
        except Exception: pass
    return {"status": "ok", "database": mongo, "timestamp": datetime.now(timezone.utc).isoformat()}

@app.get("/api/stores")
async def list_stores(category: Optional[str] = None, q: Optional[str] = None, limit: int = Query(100, le=500)):
    query = {"active": True}
    if category and category != "all": query["category"] = category
    if q: query["$or"] = [{"name": {"$regex": q, "$options": "i"}}, {"address": {"$regex": q, "$options": "i"}}]
    docs = await collection().stores.find(query).limit(limit).to_list(length=limit)
    return [serialize(x) for x in docs]

@app.post("/api/stores", status_code=201)
async def create_store(payload: StoreIn):
    doc = payload.model_dump(); doc.update(active=True, created_at=datetime.now(timezone.utc).isoformat(), location={"type":"Point", "coordinates":[payload.lng,payload.lat]})
    result = await collection().stores.insert_one(doc)
    return serialize(await collection().stores.find_one({"_id": result.inserted_id}))

@app.delete("/api/stores/{store_id}")
async def delete_store(store_id: str):
    if not ObjectId.is_valid(store_id): raise HTTPException(400, "Do‘kon ID noto‘g‘ri")
    result = await collection().stores.update_one({"_id":ObjectId(store_id)}, {"$set":{"active":False}})
    if not result.matched_count: raise HTTPException(404, "Do‘kon topilmadi")
    return {"ok": True}

@app.get("/api/products")
async def list_products(store_id: Optional[str] = None, q: Optional[str] = None, category: Optional[str] = None, limit: int = Query(200, le=1000)):
    query = {}
    if store_id: query["store_id"] = store_id
    if category: query["category"] = category
    if q: query["$or"] = [{"name":{"$regex":q,"$options":"i"}}, {"brand":{"$regex":q,"$options":"i"}}]
    docs = await collection().products.find(query).limit(limit).to_list(length=limit)
    return [serialize(x) for x in docs]

@app.post("/api/products", status_code=201)
async def create_product(payload: ProductIn):
    if not ObjectId.is_valid(payload.store_id): raise HTTPException(400, "store_id noto‘g‘ri")
    if not await collection().stores.find_one({"_id":ObjectId(payload.store_id), "active":True}): raise HTTPException(404, "Do‘kon topilmadi")
    doc = payload.model_dump(); doc["created_at"] = datetime.now(timezone.utc).isoformat()
    result = await collection().products.insert_one(doc)
    return serialize(await collection().products.find_one({"_id":result.inserted_id}))

@app.patch("/api/products/{product_id}/stock")
async def update_stock(product_id: str, payload: ProductStockUpdate):
    if not ObjectId.is_valid(product_id): raise HTTPException(400, "Mahsulot ID noto‘g‘ri")
    update = {"stock":payload.stock}
    if payload.price is not None: update["price"] = payload.price
    result = await collection().products.update_one({"_id":ObjectId(product_id)}, {"$set":update})
    if not result.matched_count: raise HTTPException(404, "Mahsulot topilmadi")
    return serialize(await collection().products.find_one({"_id":ObjectId(product_id)}))

@app.get("/api/admin/stats")
async def admin_stats():
    c = collection()
    return {"stores": await c.stores.count_documents({"active":True}), "products": await c.products.count_documents({}), "users": await c.users.count_documents({})}
