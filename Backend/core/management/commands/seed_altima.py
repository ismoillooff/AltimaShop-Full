from django.core.management.base import BaseCommand
from django.conf import settings
import shutil

from core.models import Category, HeroSection, Product, Review, SiteSettings


class Command(BaseCommand):
    help = "ALTIMA demo ma'lumotlarini yaratadi yoki yangilaydi"

    def handle(self, *args, **options):
        project_root = settings.BASE_DIR.parent
        assets_dir = project_root / "Front" / "src" / "assets"
        public_dir = project_root / "Front" / "public"

        def copy_media(source, folder, filename):
            source = source if hasattr(source, "is_absolute") else assets_dir / source
            source_path = source if source.is_absolute() else assets_dir / source
            if not source_path.exists():
                return ""
            target_dir = settings.MEDIA_ROOT / folder
            target_dir.mkdir(parents=True, exist_ok=True)
            target_path = target_dir / filename
            shutil.copy2(source_path, target_path)
            return f"{folder}/{filename}"

        SiteSettings.objects.update_or_create(
            id=1,
            defaults={
                "site_name": "ALTIMA SHOP",
                "logo": copy_media(public_dir / "icon.png", "settings", "icon.png"),
                "phone": "+998 71 200 70 70",
                "email": "ops@altimashop.uz",
                "address": "Toshkent sh., Amir Temur ko'chasi 108",
                "work_time": "Dushanba-Yakshanba · 09:00-22:00",
                "instagram": "https://instagram.com/altimashop_tactical",
                "telegram": "https://t.me/altimashop",
            },
        )

        HeroSection.objects.update_or_create(
            id=1,
            defaults={
                "eyebrow": "Vazifaga tayyor · Bahor kolleksiyasi 2026",
                "badge": "Vazifaga tayyor · Bahor kolleksiyasi 2026",
                "headline_top": "KUCH",
                "headline_middle": "UCHUN",
                "headline_accent": "YARATILGAN.",
                "headline_muted": "XIZMAT",
                "headline_after_muted": "UCHUN",
                "headline_italic": "SINOVDAN O'TGAN.",
                "description": "Professional military, tactical va outdoor oyoq kiyimlar. Har bir model askar va xavfsizlik xodimlari uchun jangovor sharoitlarda sinovdan o'tgan.",
                "primary_cta": "Katalogni ko'rish",
                "secondary_cta": "Harbiy seriya",
                "top_left_meta": "41'18N · 69'16E",
                "top_second_meta": "OPS-2026-02",
                "top_right_meta": "YOZUV",
                "image": copy_media("hero-tactical.jpg", "hero", "hero-tactical.jpg"),
                "image_kicker": "MODEL",
                "image_model_code": "ALT-CB-08",
                "image_status": "Jangga tayyor",
                "featured_kicker": "Tavsiya etilgan model",
                "featured_name": 'Phantom Combat 8"',
                "featured_tag_one": "Suv o'tkazmas",
                "featured_tag_two": "Sirpanmaydi",
                "price_label": "Narx",
                "featured_price": "1 890 000",
                "stats": [
                    {"value": "15K+", "label": "Faol foydalanuvchi"},
                    {"value": "MIL-SPEC", "label": "Sertifikatlangan daraja"},
                    {"value": "-40°C", "label": "Sovuqda sinalgan"},
                ],
                "specs": [
                    {"label": "Vazn", "value": "640 g"},
                    {"label": "Material", "value": "Cordura 1000D"},
                    {"label": "Taglik", "value": "Vibram MIL"},
                    {"label": "Himoya", "value": "IP67"},
                ],
            },
        )

        categories = [
            ("Jangovar botinkalar", "combat-boots", "01", "Shield", True, "cat-combat.jpg"),
            ("Taktik xizmat", "tactical-duty", "02", "Crosshair", True, "boot-tactical.jpg"),
            ("Dala trekkingi", "field-trekking", "03", "Mountain", True, "cat-outdoor.jpg"),
            ("Cho'l taktikasi", "desert-tactical", "04", "Flame", False, "cat-desert.jpg"),
            ("Qishki armiya", "winter-army", "05", "Snowflake", True, "boot-winter.jpg"),
            ("Shahar patruli", "urban-patrol", "06", "Home", False, "product-1.jpg"),
        ]
        category_map = {}
        for index, (name, slug, code, icon, featured, image_name) in enumerate(categories, start=1):
            category, _ = Category.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "code": code,
                    "icon": icon,
                    "featured": featured,
                    "sort_order": index,
                    "image": copy_media(image_name, "categories", image_name),
                    "description": f"{name} uchun tanlangan ALTIMA modellari.",
                },
            )
            category_map[slug] = category

        products = [
            ('Phantom Combat 8"', "ALT-CB-08", "combat-boots", 1890000, 2190000, 87, ["Jangovar", "Suv o'tkazmas"], True, True, "boot-combat.jpg"),
            ("Ranger Tactical Olive", "ALT-TC-05", "tactical-duty", 2290000, 0, 34, ["Taktik", "Zarba yutadi"], False, True, "boot-tactical.jpg"),
            ("Desert Storm MK II", "ALT-DS-02", "desert-tactical", 2090000, 2390000, 52, ["Cho'l", "Nafas oladi"], True, True, "boot-desert.jpg"),
            ("Arctic Recon Winter", "ALT-WT-11", "winter-army", 2590000, 0, 19, ["Qishki", "-40°C"], False, True, "boot-winter.jpg"),
            ("Urban Patrol Mid", "ALT-UP-04", "urban-patrol", 1690000, 1890000, 64, ["Shahar", "Yengil"], False, False, "product-1.jpg"),
            ("Recon Low Black", "ALT-RL-09", "tactical-duty", 1490000, 0, 41, ["Tezkor", "Past profil"], False, False, "product-2.jpg"),
            ("Guard Pro Leather", "ALT-GP-12", "combat-boots", 1990000, 2150000, 55, ["Teri", "Xizmat"], True, False, "product-3.jpg"),
            ("Storm Runner GTX", "ALT-SR-07", "field-trekking", 2190000, 0, 33, ["Yomg'ir", "Ushlash"], False, False, "product-4.jpg"),
            ("Alpha Duty Sand", "ALT-AD-03", "desert-tactical", 1790000, 0, 72, ["Cho'l", "Nafas oladi"], False, False, "boot-desert.jpg"),
            ('Night Ops 6"', "ALT-NO-06", "combat-boots", 2390000, 2650000, 28, ["Qora", "Maxfiy"], True, False, "boot-combat.jpg"),
            ("Tundra Shield", "ALT-TS-14", "winter-army", 2690000, 0, 24, ["Qishki", "Issiq"], False, False, "boot-winter.jpg"),
            ("Olive Field MK I", "ALT-OF-01", "tactical-duty", 1850000, 2050000, 49, ["Dala", "Mustahkam"], False, False, "boot-tactical.jpg"),
            ("Rapid Response", "ALT-RR-10", "tactical-duty", 1590000, 0, 91, ["Tezkor", "Yengil"], False, False, "product-2.jpg"),
            ("Commander Elite", "ALT-CE-15", "combat-boots", 2890000, 3150000, 16, ["Premium", "Teri"], True, False, "product-3.jpg"),
            ("Trail Force", "ALT-TF-18", "field-trekking", 1750000, 0, 58, ["Trekking", "Taglik"], False, False, "cat-outdoor.jpg"),
            ("Barracks Classic", "ALT-BC-20", "urban-patrol", 1390000, 1590000, 104, ["Klassik", "Kunlik"], False, False, "product-1.jpg"),
        ]
        for index, (name, sku, category_slug, price, old_price, stock, tags, hot, featured, image_name) in enumerate(products, start=1):
            Product.objects.update_or_create(
                sku=sku,
                defaults={
                    "name": name,
                    "category": category_map[category_slug],
                    "price": price,
                    "old_price": old_price,
                    "stock": stock,
                    "tags": tags,
                    "hot": hot,
                    "featured": featured,
                    "status": "active",
                    "sort_order": index,
                    "image": copy_media(image_name, "products", f"{sku.lower()}.jpg"),
                    "description": "Professional xizmat va outdoor sharoitlari uchun mos model.",
                },
            )

        for name, role, text in [
            ("Serj. Kamol R.", "Maxsus bo'linma xodimi", "Tog'da 12 soatlik operatsiyada Phantom Combat ishonchli ishladi."),
            ("Bekzod A.", "Politsiya xodimi", "Yarim yil kiyaman, taglik hali yangi kabi."),
            ("Jasur M.", "Dala yo'lboshchisi", "Desert Storm yengil, nafas oluvchi va mustahkam."),
        ]:
            Review.objects.get_or_create(name=name, defaults={"role": role, "text": text, "rating": 5})

        self.stdout.write(self.style.SUCCESS("ALTIMA backend demo ma'lumotlari tayyor."))
