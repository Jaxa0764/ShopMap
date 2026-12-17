# ShopMap — MVP 0.1.0

ShopMap — Farg‘ona shahridagi do‘konlarni xaritadan topish, mahsulot katalogini ko‘rish va do‘konga borishdan oldin mavjudlikni tekshirish uchun startup prototipi.

## Hozirgi versiyada bor
- React + Vite responsive interfeys (desktop va mobil ekranlar)
- OpenStreetMap + Leaflet xaritasi, do‘kon markerlari va brauzer geolokatsiyasi
- Do‘kon kategoriyalari, qidiruv va do‘kon tafsilotlari
- Mahsulot katalogi, narxlar, do‘kon bo‘yicha ko‘rish
- Sevimli do‘konlar, profil va mobil pastki menyu
- Demo admin panel: do‘kon/mahsulot qo‘shish va o‘chirish (hozircha brauzer xotirasida)
- FastAPI + MongoDB backend API skeleti
- Capacitor orqali Android loyihasiga aylantirish sozlamasi

> Muhim: xaritadagi do‘konlar, mahsulotlar va narxlar hozircha namuna ma’lumotlar. Ular real savdo nuqtalari bilan tasdiqlanmagan. Demo admin paneldagi o‘zgarishlar sahifa yangilanganda yo‘qoladi; backend API esa MongoDB ishga tushirilgandan keyin ishlaydi. Login/role-based access va haqiqiy do‘kon egasi kabineti keyingi bosqichda qo‘shiladi.

## 1. Kerakli dasturlar
- Node.js 20 yoki undan yuqori
- Python 3.11 yoki undan yuqori
- MongoDB Community Server (yoki MongoDB Atlas)
- Android Studio — Android APK yaratish uchun

Docker shart emas. MongoDB'ni Windows uchun alohida o‘rnatish yoki Atlas bulut bazasidan foydalanish mumkin.

## 2. Frontendni ishga tushirish
Windows PowerShell'da:

```powershell
cd shopmap/frontend
npm install
npm run dev
```

Brauzerda `http://localhost:5173` manzilini oching.

## 3. Backendni ishga tushirish
Yangi terminal:

```powershell
cd shopmap/backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

`.env` ichidagi `MONGODB_URL` qiymatini MongoDB manzilingizga moslang. So‘ng:

```powershell
uvicorn app.main:app --reload --port 8000
```

API hujjatlari: `http://localhost:8000/docs`

Demo ma’lumotlarni MongoDB'ga yuklash:

```powershell
python seed.py
```

## 4. Android ilovasini yaratish
Android Studio va Android SDK o‘rnatilgach:

```powershell
cd shopmap/frontend
npm install
npm run android:add
npm run android:sync
npm run android:open
```

Android Studio ichida emulator yoki USB orqali ulangan telefonda ishga tushiring. APK uchun Android Studio'da **Build > Build Bundle(s) / APK(s) > Build APK(s)** ni tanlang.

## 5. Muhim keyingi bosqichlar
1. Backend API'ni frontend bilan ulash.
2. JWT login, foydalanuvchi/do‘kon egasi/admin rollari va ruxsatlar.
3. Do‘kon egasining kabineti: mahsulot, narx va qoldiqni yangilash.
4. Haqiqiy do‘konlar va ularning koordinatalarini tekshirish, egalaridan rozilik olish.
5. Mahsulot mavjudligini real vaqtga yaqin yangilash va ma’lumotning oxirgi yangilangan vaqtini ko‘rsatish.
6. Android geolocation permission va release build sinovi.

## API yo‘llari
- `GET /api/health`
- `GET /api/stores?category=grocery&q=baraka`
- `POST /api/stores`
- `DELETE /api/stores/{store_id}` (soft delete)
- `GET /api/products?store_id=...&q=sut`
- `POST /api/products`
- `PATCH /api/products/{product_id}/stock`
- `GET /api/admin/stats`

## Loyiha tuzilishi

```text
shopmap/
  frontend/       React, Vite, Leaflet, Capacitor
  backend/        FastAPI, MongoDB API
  docker-compose.yml  (ixtiyoriy MongoDB container)
  README.md
```
