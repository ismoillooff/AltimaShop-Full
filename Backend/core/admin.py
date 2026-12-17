from django.contrib import admin

from .models import (
    Category,
    ContactMessage,
    HeroSection,
    NewsletterSubscriber,
    Order,
    OrderItem,
    Product,
    ProductImage,
    Review,
    SiteSettings,
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ("site_name", "phone", "email", "enable_orders", "updated_at")
    fieldsets = (
        (None, {"fields": ("site_name", "logo", "phone", "email", "address", "map_embed", "work_time")}),
        ("Ijtimoiy tarmoqlar", {"fields": ("instagram", "telegram")}),
        ("Telegram Bot (Xabarnomalar uchun)", {"fields": ("telegram_bot_token", "telegram_chat_id")}),
        ("Boshqa sozlamalar", {"fields": ("enable_orders", "enable_dark_theme")}),
    )


@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    list_display = ("headline_top", "headline_accent", "featured_name", "is_published", "updated_at")
    list_filter = ("is_published",)
    fieldsets = (
        ("Asosiy matnlar", {"fields": ("eyebrow", "badge", "headline_top", "headline_middle", "headline_accent", "headline_muted", "headline_after_muted", "headline_italic", "description")}),
        ("Buttonlar", {"fields": ("primary_cta", "primary_cta_url", "secondary_cta", "secondary_cta_url")}),
        ("Meta va rasm", {"fields": ("top_left_meta", "top_second_meta", "top_right_meta", "image", "image_url", "image_kicker", "image_model_code", "image_status")}),
        ("Ko'rsatkichlar", {"fields": ("stats", "specs_title", "specs")}),
        ("Pastki overlay", {"fields": ("featured_kicker", "featured_name", "featured_tag_one", "featured_tag_two", "price_label", "featured_price", "is_published")}),
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "featured", "is_active", "sort_order")
    list_filter = ("featured", "is_active")
    search_fields = ("name", "description", "slug")
    prepopulated_fields = {"slug": ("name",)}


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "category", "price", "stock", "status", "featured", "hot")
    list_filter = ("status", "featured", "hot", "category")
    search_fields = ("name", "sku", "description")
    prepopulated_fields = {"slug": ("name", "sku")}
    inlines = [ProductImageInline]


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("subtotal",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "phone", "city", "total", "status", "created_at")
    list_filter = ("status", "city")
    search_fields = ("customer", "phone", "address")
    inlines = [OrderItemInline]


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "is_read", "created_at")
    list_filter = ("is_read",)
    search_fields = ("name", "phone", "email", "message")


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("email",)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "rating", "is_published", "created_at")
    list_filter = ("rating", "is_published")
    search_fields = ("name", "role", "text")
