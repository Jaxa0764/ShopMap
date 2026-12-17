import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from app.config import settings

IDS = {f"s{i}": ObjectId() for i in range(1, 7)}
STORES = [
 {"_id":IDS["s1"],"name":"Korzinka — Mustaqillik","category":"grocery","category_name":"Supermarket","address":"Mustaqillik ko‘chasi, 12","lat":40.3864,"lng":71.7864,"rating":4.8,"active":True},
 {"_id":IDS["s2"],"name":"Baraka Market","category":"grocery","category_name":"Oziq-ovqat","address":"Al-Farg‘oniy ko‘chasi, 45","lat":40.3912,"lng":71.7818,"rating":4.6,"active":True},
 {"_id":IDS["s3"],"name":"Techno House","category":"electronics","category_name":"Elektronika","address":"Navbahor ko‘chasi, 8","lat":40.3808,"lng":71.7928,"rating":4.9,"active":True},
 {"_id":IDS["s4"],"name":"Urban Style","category":"clothes","category_name":"Kiyim-kechak","address":"Sohibqiron Temur ko‘chasi, 21","lat":40.3952,"lng":71.7902,"rating":4.7,"active":True},
 {"_id":IDS["s5"],"name":"Ziyo Dorixona","category":"pharmacy","category_name":"Dorixona","address":"Alisher Navoiy ko‘chasi, 6","lat":40.3778,"lng":71.7805,"rating":4.5,"active":True},
 {"_id":IDS["s6"],"name":"Home & Decor","category":"home","category_name":"Uy-ro‘zg‘or","address":"Yangi bozor, 3-qator","lat":40.3890,"lng":71.8004,"rating":4.6,"active":True}
]
PRODUCTS = [
 {"name":"Sut 1 litr","brand":"Musaffo","price":12000,"unit":"1 dona","store_id":str(IDS["s1"]),"category":"grocery","stock":True},
 {"name":"Tuxum","brand":"Fermadan","price":18000,"unit":"10 dona","store_id":str(IDS["s1"]),"category":"grocery","stock":True},
 {"name":"Non","brand":"Tandir non","price":4000,"unit":"1 dona","store_id":str(IDS["s2"]),"category":"grocery","stock":True},
 {"name":"Olma","brand":"Mahalliy","price":16000,"unit":"1 kg","store_id":str(IDS["s2"]),"category":"grocery","stock":True},
 {"name":"Simsiz quloqchin","brand":"SoundPro","price":289000,"unit":"1 dona","store_id":str(IDS["s3"]),"category":"electronics","stock":True},
 {"name":"Sport krossovka","brand":"Urban","price":349000,"unit":"1 juft","store_id":str(IDS["s4"]),"category":"clothes","stock":True},
 {"name":"Vitamin C","brand":"Health+","price":32000,"unit":"1 qadoq","store_id":str(IDS["s5"]),"category":"pharmacy","stock":True},
 {"name":"Aromatik sham","brand":"HomeMood","price":45000,"unit":"1 dona","store_id":str(IDS["s6"]),"category":"home","stock":True}
]
async def main():
 client=AsyncIOMotorClient(settings.mongodb_url); db=client[settings.database_name]
 await db.stores.delete_many({}); await db.products.delete_many({})
 await db.stores.insert_many(STORES); await db.products.insert_many(PRODUCTS)
 print(f"Seed tayyor: {len(STORES)} do‘kon, {len(PRODUCTS)} mahsulot")
 client.close()
if __name__ == '__main__': asyncio.run(main())
