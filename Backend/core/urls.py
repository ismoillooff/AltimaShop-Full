from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    CategoryViewSet,
    ContactMessageViewSet,
    HeroSectionViewSet,
    NewsletterSubscriberViewSet,
    OrderViewSet,
    ProductImageViewSet,
    ProductViewSet,
    ReviewViewSet,
    SiteSettingsViewSet,
    dashboard_stats,
    site_home,
)

router = DefaultRouter()
router.register("settings", SiteSettingsViewSet, basename="settings")
router.register("hero", HeroSectionViewSet, basename="hero")
router.register("categories", CategoryViewSet, basename="categories")
router.register("products", ProductViewSet, basename="products")
router.register("product-images", ProductImageViewSet, basename="product-images")
router.register("orders", OrderViewSet, basename="orders")
router.register("messages", ContactMessageViewSet, basename="messages")
router.register("newsletter", NewsletterSubscriberViewSet, basename="newsletter")
router.register("reviews", ReviewViewSet, basename="reviews")

urlpatterns = [
    path("", include(router.urls)),
    path("site/home/", site_home, name="site-home"),
    path("dashboard/stats/", dashboard_stats, name="dashboard-stats"),
]
