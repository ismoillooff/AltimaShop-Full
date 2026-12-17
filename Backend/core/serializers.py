import requests
import json
from rest_framework import serializers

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


def send_telegram_order_notification(order):
    settings = SiteSettings.objects.order_by("-updated_at").first()
    if not settings or not settings.enable_notifications or not settings.telegram_bot_token or not settings.telegram_chat_id:
        return

    message = f"<b>🆕 Yangi buyurtma #{order.id}</b>\n\n"
    message += f"👤 <b>Mijoz:</b> {order.customer}\n"
    message += f"📞 <b>Telefon:</b> {order.phone}\n"
    if order.address:
        message += f"📍 <b>Manzil:</b> {order.address}\n"
    if order.city:
        message += f"🏙 <b>Shahar:</b> {order.city}\n"

    message += "\n📦 <b>Mahsulotlar:</b>\n"
    for item in order.items.all():
        message += f"- {item.product.name} ({item.quantity} x {item.price:,} so'm)\n"

    message += f"\n💰 <b>Umumiy summa:</b> {order.total:,} so'm"
    if order.note:
        message += f"\n\n📝 <b>Izoh:</b> {order.note}"

    url = f"https://api.telegram.org/bot{settings.telegram_bot_token}/sendMessage"
    payload = {
        "chat_id": settings.telegram_chat_id,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"Error sending telegram message: {e}")


class AbsoluteMediaMixin:
    def absolute_url(self, obj, field_name="image"):
        request = self.context.get("request")
        field = getattr(obj, field_name, None)
        if field:
            url = field.url
            return request.build_absolute_uri(url) if request else url
        fallback = getattr(obj, "image_url", "")
        return fallback


class SiteSettingsSerializer(AbsoluteMediaMixin, serializers.ModelSerializer):
    logo_url = serializers.SerializerMethodField()

    class Meta:
        model = SiteSettings
        fields = "__all__"

    def get_logo_url(self, obj):
        return self.absolute_url(obj, "logo")


class HeroSectionSerializer(AbsoluteMediaMixin, serializers.ModelSerializer):
    image_src = serializers.SerializerMethodField()

    class Meta:
        model = HeroSection
        fields = "__all__"

    def get_image_src(self, obj):
        return self.absolute_url(obj)

    def to_internal_value(self, data):
        if hasattr(data, "dict"):
            data = data.dict()
        else:
            data = data.copy()

        for field in ["stats", "specs"]:
            if field in data:
                val = data[field]
                if isinstance(val, str):
                    try:
                        data[field] = json.loads(val)
                    except (json.JSONDecodeError, TypeError):
                        data[field] = [] if field == "stats" else {}
        return super().to_internal_value(data)


class CategorySerializer(AbsoluteMediaMixin, serializers.ModelSerializer):
    image_src = serializers.SerializerMethodField()
    products_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = "__all__"

    def get_image_src(self, obj):
        return self.absolute_url(obj)


class ProductImageSerializer(serializers.ModelSerializer):
    image_src = serializers.SerializerMethodField()

    class Meta:
        model = ProductImage
        fields = "__all__"

    def get_image_src(self, obj):
        request = self.context.get("request")
        url = obj.image.url
        return request.build_absolute_uri(url) if request else url


class ProductSerializer(AbsoluteMediaMixin, serializers.ModelSerializer):
    image_src = serializers.SerializerMethodField()
    category_name = serializers.CharField(source="category.name", read_only=True)
    gallery = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = "__all__"

    def get_image_src(self, obj):
        return self.absolute_url(obj)

    def to_internal_value(self, data):
        if hasattr(data, "dict"):
            data = data.dict()
        else:
            data = data.copy()

        for field in ["tags", "specs"]:
            if field in data:
                val = data[field]
                if isinstance(val, str):
                    try:
                        data[field] = json.loads(val)
                    except (json.JSONDecodeError, TypeError):
                        if field == "tags":
                            data[field] = [t.strip() for t in val.split(",") if t.strip()]
                        else:
                            data[field] = {}
        return super().to_internal_value(data)


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    subtotal = serializers.IntegerField(read_only=True)

    class Meta:
        model = OrderItem
        fields = "__all__"
        read_only_fields = ["order"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, required=False)

    class Meta:
        model = Order
        fields = "__all__"

    def create(self, validated_data):
        items = validated_data.pop("items", [])
        order = Order.objects.create(**validated_data)
        total = 0
        for item in items:
            product = item["product"]
            price = item.get("price") or product.price
            quantity = item.get("quantity", 1)
            OrderItem.objects.create(order=order, product=product, quantity=quantity, price=price)
            total += price * quantity

        if total and not order.total:
            order.total = total
            order.save(update_fields=["total"])

        # Send Telegram notification
        send_telegram_order_notification(order)

        return order


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = "__all__"
        read_only_fields = ["is_read"]


class NewsletterSubscriberSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsletterSubscriber
        fields = "__all__"


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"
