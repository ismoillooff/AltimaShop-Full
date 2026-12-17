from django.db.models import Count, Q
from rest_framework import filters, status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import (
    Category,
    ContactMessage,
    HeroSection,
    NewsletterSubscriber,
    Order,
    Product,
    ProductImage,
    Review,
    SiteSettings,
)
from .serializers import (
    CategorySerializer,
    ContactMessageSerializer,
    HeroSectionSerializer,
    NewsletterSubscriberSerializer,
    OrderSerializer,
    ProductImageSerializer,
    ProductSerializer,
    ReviewSerializer,
    SiteSettingsSerializer,
)


class SiteSettingsViewSet(viewsets.ModelViewSet):
    queryset = SiteSettings.objects.all()
    serializer_class = SiteSettingsSerializer
    permission_classes = [AllowAny]


class HeroSectionViewSet(viewsets.ModelViewSet):
    queryset = HeroSection.objects.all().order_by("-updated_at")
    serializer_class = HeroSectionSerializer
    permission_classes = [AllowAny]


class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "description", "slug"]
    ordering_fields = ["sort_order", "name", "created_at"]

    def get_queryset(self):
        queryset = Category.objects.annotate(products_count=Count("products"))
        if self.request.query_params.get("active") == "1":
            queryset = queryset.filter(is_active=True)
        if self.request.query_params.get("featured") == "1":
            queryset = queryset.filter(featured=True)
        return queryset


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "slug", "sku", "description", "category__name"]
    ordering_fields = ["price", "stock", "rating", "created_at", "sort_order"]

    def get_queryset(self):
        queryset = Product.objects.select_related("category").prefetch_related("gallery")
        status_param = self.request.query_params.get("status")
        if status_param:
            queryset = queryset.filter(status=status_param)
        category = self.request.query_params.get("category")
        if category:
            queryset = queryset.filter(Q(category__slug=category) | Q(category_id=category))
        slug = self.request.query_params.get("slug")
        if slug:
            queryset = queryset.filter(slug=slug)
        exclude_id = self.request.query_params.get("exclude")
        if exclude_id:
            queryset = queryset.exclude(id=exclude_id)
        if self.request.query_params.get("featured") == "1":
            queryset = queryset.filter(featured=True)
        if self.request.query_params.get("hot") == "1":
            queryset = queryset.filter(hot=True)
        return queryset

    def get_object(self):
        lookup_value = self.kwargs.get(self.lookup_field, "")
        if isinstance(lookup_value, str) and not lookup_value.isdigit():
            queryset = self.filter_queryset(self.get_queryset())
            obj = queryset.filter(slug=lookup_value).first()
            if obj is None:
                from django.http import Http404
                raise Http404("Mahsulot topilmadi")
            self.check_object_permissions(self.request, obj)
            return obj
        return super().get_object()


class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.select_related("product")
    serializer_class = ProductImageSerializer
    permission_classes = [AllowAny]


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.prefetch_related("items__product")
    serializer_class = OrderSerializer
    permission_classes = [AllowAny]


class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [AllowAny]


class NewsletterSubscriberViewSet(viewsets.ModelViewSet):
    queryset = NewsletterSubscriber.objects.all()
    serializer_class = NewsletterSubscriberSerializer
    permission_classes = [AllowAny]


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return super().get_queryset()


@api_view(["GET"])
@permission_classes([AllowAny])
def site_home(request):
    settings_obj = SiteSettings.objects.order_by("-updated_at").first()
    hero = HeroSection.objects.filter(is_published=True).order_by("-updated_at").first()
    categories = Category.objects.filter(is_active=True).annotate(products_count=Count("products"))[:8]
    products = Product.objects.filter(status="active").select_related("category")[:16]
    reviews = Review.objects.filter(is_published=True)[:6]

    return Response(
        {
            "settings": SiteSettingsSerializer(settings_obj, context={"request": request}).data if settings_obj else None,
            "hero": HeroSectionSerializer(hero, context={"request": request}).data if hero else None,
            "categories": CategorySerializer(categories, many=True, context={"request": request}).data,
            "products": ProductSerializer(products, many=True, context={"request": request}).data,
            "reviews": ReviewSerializer(reviews, many=True).data,
        }
    )


@api_view(["GET"])
@permission_classes([AllowAny])
def dashboard_stats(request):
    data = {
        "products": Product.objects.count(),
        "active_products": Product.objects.filter(status="active").count(),
        "categories": Category.objects.count(),
        "orders_new": Order.objects.filter(status="new").count(),
        "orders_total": Order.objects.count(),
        "messages_unread": ContactMessage.objects.filter(is_read=False).count(),
    }
    return Response(data, status=status.HTTP_200_OK)
