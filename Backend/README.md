# ALTIMA Backend

Django + Django REST Framework asosidagi backend. U hero section, mahsulotlar, kategoriyalar, buyurtmalar, aloqa xabarlari, sharhlar, newsletter va sayt sozlamalarini boshqaradi.

## Ishga tushirish

```powershell
cd Backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_altima
python manage.py runserver 127.0.0.1:8000
```

## Asosiy URLlar

- Django admin: `http://127.0.0.1:8000/admin/`
- Public home payload: `http://127.0.0.1:8000/api/site/home/`
- Hero CRUD: `http://127.0.0.1:8000/api/hero/`
- Kategoriyalar: `http://127.0.0.1:8000/api/categories/`
- Mahsulotlar: `http://127.0.0.1:8000/api/products/`
- Product gallery: `http://127.0.0.1:8000/api/product-images/`
- Buyurtmalar: `http://127.0.0.1:8000/api/orders/`
- Aloqa xabarlari: `http://127.0.0.1:8000/api/messages/`
- Newsletter: `http://127.0.0.1:8000/api/newsletter/`
- Sharhlar: `http://127.0.0.1:8000/api/reviews/`
- Dashboard statistika: `http://127.0.0.1:8000/api/dashboard/stats/`

## Frontend ulanishi

Frontend default holatda `http://127.0.0.1:8000/api` ga ulanadi. Boshqa URL kerak bo‘lsa `Front/.env` ichida yozing:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

`/products` va `/catalog` sahifalari backenddan mahsulot va kategoriyalarni oladi. API o‘chiq bo‘lsa, mavjud local fallback data ishlaydi.
