<div align="center">

# ALTIMA SHOP

### Katalog · Buyurtmalar · Django API · TanStack Start

**Taktik va outdoor mahsulotlar do‘konining to‘liq frontend va backend manbasi**

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.1-092E20?logo=django&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-strict-3178C6?logo=typescript&logoColor=white)
![TanStack](https://img.shields.io/badge/TanStack-Start-EF4444)

[Sayt](https://altimashop.uz) · [API](https://api.altimashop.uz/api/products/) · [Dasturchi](https://t.me/ismoillooff)

</div>

---

## 📖 Loyiha haqida

ALTIMA SHOP mahsulotlarni tanishtirish, kategoriyalar bo‘yicha ko‘rish, savat va buyurtma jarayonini birlashtiradi. Frontend TanStack Start yordamida serverda render qilinadi; Django va Django REST Framework katalog, buyurtmalar va sayt kontentini boshqaradi.

Bu repo `Front/` va `Backend/` ni birga saqlaydi. Tayyor foydalanuvchi bazasi, buyurtmalar eksporti, yuklangan media va haqiqiy `.env` fayllari uning tarkibiga kirmaydi.

## 🧭 Mundarija

- [Imkoniyatlar](#-imkoniyatlar)
- [Arxitektura](#-arxitektura)
- [Tuzilma](#-loyiha-tuzilmasi)
- [Lokal o‘rnatish](#-lokal-ornatish)
- [Muhit](#️-muhit-ozgaruvchilari)
- [Build va deploy](#-build-va-deploy)
- [Tekshiruv](#-tekshiruv)
- [Aloqa](#-dasturchi-va-foydalanish-huquqi)

## ✨ Imkoniyatlar

| Qism | Vazifa |
|---|---|
| Katalog | Kategoriyalar, mahsulot kartalari, mahsulot tafsilotlari va rasmlar |
| Buyurtma | Savat va buyurtma yuborish |
| Kontent | Hero, sharhlar, aloqa xabarlari, newsletter va sayt sozlamalari |
| Boshqaruv | Django admin va backenddagi boshqaruv endpointlari |
| Interfeys | Telefon va katta ekranlarga mos React interfeysi |

## 🏗 Arxitektura

```text
Brauzer ──HTTPS──> Nginx
                    ├─ altimashop.uz       → TanStack Start / Nitro Node server
                    └─ api.altimashop.uz   → Django / Gunicorn
                                              ├─ SQLite yoki moslashtirilgan DB
                                              └─ static/ va media/
```

Frontend API o‘chiq bo‘lganda ayrim mavjud lokal katalog ma’lumotlariga tayanishi mumkin. Bu holat haqiqiy buyurtma backendda saqlanganini bildirmaydi.

## 📁 Loyiha tuzilmasi

```text
Backend/
  altima_backend/      Django settings, URL va WSGI
  core/                Modellar, API, admin va management buyruqlari
  requirements.txt
  .env.example
Front/
  src/                 Sahifalar, komponentlar, integratsiyalar va SSR entry
  public/              Statik assetlar
  vite.config.ts       TanStack Start + Nitro node-server
deploy/                Deployment shablonlari
```

## 🚀 Lokal o‘rnatish

Python 3.12+, Node.js 22 va npm kerak. Quyidagi buyruqlar Linux/macOS uchun; Windows’da virtual muhitni `.venv\Scripts\Activate.ps1` bilan faollashtiring.

```bash
git clone https://github.com/ismoillooff/AltimaShop-Full.git
cd AltimaShop-Full/Backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# .env ichida SECRET_KEY va lokal hostlarni sozlang
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_altima
python manage.py runserver 127.0.0.1:8000
```

Ikkinchi terminalda:

```bash
cd AltimaShop-Full/Front
npm ci
# .env yarating: VITE_API_BASE_URL=http://127.0.0.1:8000/api
npm run dev
```

## ⚙️ Muhit o‘zgaruvchilari

| O‘zgaruvchi | Qayerda | Vazifa |
|---|---|---|
| `SECRET_KEY` | Backend `.env` | Django maxfiy kaliti; o‘zingiz yarating |
| `DEBUG` | Backend `.env` | Lokal rejim; production’da o‘chiring |
| `ALLOWED_HOSTS` | Backend `.env` | Ruxsat etilgan hostlar |
| `CORS_ALLOWED_ORIGINS` | Backend `.env` | Frontend originlari |
| `CSRF_TRUSTED_ORIGINS` | Backend `.env` | Production HTTPS originlari |
| `VITE_API_BASE_URL` | Frontend `.env` | `/api` bilan tugaydigan backend URL |

`VITE_*` qiymatlari brauzerga chiqadi; ularga maxfiy kalit yozilmaydi. Backend bazasi qanday tanlanishini `Backend/altima_backend/` settings fayllaridan tekshiring.

## 🌍 Build va deploy

```bash
cd Front
npm ci
npm run build
NODE_ENV=production HOST=127.0.0.1 PORT=8114 node .output/server/index.mjs
```

Frontend faqat statik `dist/` emas: amaldagi konfiguratsiya Nitro `node-server` chiqishini ishlatadi. Backend uchun Gunicorn o‘rnating va alohida jarayon sifatida ishga tushiring:

```bash
cd Backend
pip install gunicorn
gunicorn altima_backend.wsgi:application --bind 127.0.0.1:8113 --workers 3
```

Amaldagi ko‘chirilgan serverda backend `8113`, frontend `8114` portida ishlaydi. Boshqa serverda port, katalog, host, sertifikat va Nginx sozlamalarini o‘sha muhitga moslang. Django `static` va foydalanuvchi `media` fayllari alohida xizmat qilinadi.

## 🧪 Tekshiruv

```bash
cd Backend
python manage.py check
python manage.py test
curl http://127.0.0.1:8000/api/products/
cd ../Front
npm run lint
npm run build
```

API xaritasi va seed jarayoni: [Backend README](Backend/README.md). Buyurtma yaratish sinovlarini alohida lokal bazada bajaring.

## 🤝 Dasturchi va foydalanish huquqi

**Hayotbek Ismoilov — Ismoillooff**

[Portfolio](https://ismoillooff.uz/uz) · [Telegram](https://t.me/ismoillooff) · [GitHub](https://github.com/ismoillooff) · [Instagram](https://instagram.com/ismoillooff)

ALTIMA SHOP nomi va brend materiallari tegishli egalariga tegishli. Reponing public bo‘lishi kod yoki brenddan cheklanmagan foydalanish huquqini bermaydi; qayta foydalanish shartlarini muallif bilan kelishing.
