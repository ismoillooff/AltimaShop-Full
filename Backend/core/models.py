from django.db import models
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SiteSettings(TimeStampedModel):
    site_name = models.CharField(max_length=120, default="ALTIMA SHOP")
    logo = models.FileField(upload_to="settings/", blank=True, null=True)
    phone = models.CharField(max_length=40, default="+998 71 200 70 70")
    email = models.EmailField(default="ops@altimashop.uz")
    address = models.CharField(max_length=255, default="Toshkent sh., Amir Temur ko'chasi 108")
    map_embed = models.TextField(blank=True, verbose_name="Google Maps iframe yoki embed URL")
    work_time = models.CharField(max_length=120, default="Dushanba-Yakshanba · 09:00-22:00")
    instagram = models.URLField(blank=True)
    telegram = models.URLField(blank=True)
    telegram_bot_token = models.CharField(max_length=200, blank=True, verbose_name="Telegram Bot Tokeni")
    telegram_chat_id = models.CharField(max_length=100, blank=True, verbose_name="Telegram Kanal ID")
    enable_notifications = models.BooleanField(default=True, verbose_name="Telegram xabarnomalari")
    enable_orders = models.BooleanField(default=True)
    enable_dark_theme = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Sayt sozlamasi"
        verbose_name_plural = "Sayt sozlamalari"

    def __str__(self):
        return self.site_name


class HeroSection(TimeStampedModel):
    eyebrow = models.CharField(max_length=180, default="Vazifaga tayyor · Bahor kolleksiyasi 2026")
    badge = models.CharField(max_length=180, default="Vazifaga tayyor · Bahor kolleksiyasi 2026")
    headline_top = models.CharField(max_length=80, default="KUCH")
    headline_middle = models.CharField(max_length=80, default="UCHUN")
    headline_accent = models.CharField(max_length=120, default="YARATILGAN.")
    headline_muted = models.CharField(max_length=80, default="XIZMAT")
    headline_after_muted = models.CharField(max_length=80, default="UCHUN")
    headline_italic = models.CharField(max_length=120, default="SINOVDAN O'TGAN.")
    description = models.TextField(default="Professional military, tactical va outdoor oyoq kiyimlar. Har bir model askar va xavfsizlik xodimlari uchun jangovor sharoitlarda sinovdan o'tgan.")
    primary_cta = models.CharField(max_length=80, default="Katalogni ko'rish")
    primary_cta_url = models.CharField(max_length=120, default="/catalog")
    secondary_cta = models.CharField(max_length=80, default="Harbiy seriya")
    secondary_cta_url = models.CharField(max_length=120, default="/products")
    top_left_meta = models.CharField(max_length=80, default="41'18N · 69'16E")
    top_second_meta = models.CharField(max_length=80, default="OPS-2026-02")
    top_right_meta = models.CharField(max_length=80, default="YOZUV")
    image = models.FileField(upload_to="hero/", blank=True, null=True)
    image_url = models.CharField(max_length=500, blank=True)
    image_kicker = models.CharField(max_length=80, default="MODEL")
    image_model_code = models.CharField(max_length=80, default="ALT-CB-08")
    image_status = models.CharField(max_length=80, default="Jangga tayyor")
    specs_title = models.CharField(max_length=120, default="Taktik ko'rsatkichlar")
    specs = models.JSONField(default=list, blank=True)
    stats = models.JSONField(default=list, blank=True)
    featured_kicker = models.CharField(max_length=120, default="Tavsiya etilgan model")
    featured_name = models.CharField(max_length=120, default='Phantom Combat 8"')
    featured_tag_one = models.CharField(max_length=80, default="Suv o'tkazmas")
    featured_tag_two = models.CharField(max_length=80, default="Sirpanmaydi")
    price_label = models.CharField(max_length=80, default="Narx")
    featured_price = models.CharField(max_length=80, default="1 890 000")
    is_published = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Hero section"
        verbose_name_plural = "Hero section"

    def __str__(self):
        return self.headline_accent


class Category(TimeStampedModel):
    name = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    code = models.CharField(max_length=20, blank=True)
    description = models.TextField(blank=True)
    image = models.FileField(upload_to="categories/", blank=True, null=True)
    image_url = models.CharField(max_length=500, blank=True)
    icon = models.CharField(max_length=60, default="Shield")
    sort_order = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Product(TimeStampedModel):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("draft", "Draft"),
        ("archived", "Archived"),
    ]

    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    name = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    sku = models.CharField(max_length=80, unique=True)
    price = models.PositiveIntegerField(default=0)
    old_price = models.PositiveIntegerField(default=0)
    stock = models.PositiveIntegerField(default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.8)
    tags = models.JSONField(default=list, blank=True)
    specs = models.JSONField(default=dict, blank=True)
    description = models.TextField(blank=True)
    image = models.FileField(upload_to="products/", blank=True, null=True)
    image_url = models.CharField(max_length=500, blank=True)
    hot = models.BooleanField(default=False)
    featured = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "-created_at"]
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.name}-{self.sku}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} · {self.sku}"


class ProductImage(TimeStampedModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="gallery")
    image = models.FileField(upload_to="products/gallery/")
    alt = models.CharField(max_length=180, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "Mahsulot rasmi"
        verbose_name_plural = "Mahsulot rasmlari"

    def __str__(self):
        return self.alt or self.product.name


class Order(TimeStampedModel):
    STATUS_CHOICES = [
        ("new", "Yangi"),
        ("confirmed", "Tasdiqlandi"),
        ("shipping", "Yetkazilmoqda"),
        ("done", "Yakunlandi"),
        ("cancelled", "Bekor qilindi"),
    ]

    customer = models.CharField(max_length=160)
    phone = models.CharField(max_length=40)
    city = models.CharField(max_length=120, blank=True)
    address = models.CharField(max_length=255, blank=True)
    note = models.TextField(blank=True)
    total = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"

    def __str__(self):
        return f"#{self.id} · {self.customer}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    price = models.PositiveIntegerField(default=0)

    @property
    def subtotal(self):
        return self.quantity * self.price

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"


class ContactMessage(TimeStampedModel):
    name = models.CharField(max_length=160)
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Aloqa xabari"
        verbose_name_plural = "Aloqa xabarlari"

    def __str__(self):
        return self.name


class NewsletterSubscriber(TimeStampedModel):
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Obunachi"
        verbose_name_plural = "Obunachilar"

    def __str__(self):
        return self.email


class Review(TimeStampedModel):
    name = models.CharField(max_length=160)
    role = models.CharField(max_length=160, blank=True)
    text = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Sharh"
        verbose_name_plural = "Sharhlar"

    def __str__(self):
        return self.name
