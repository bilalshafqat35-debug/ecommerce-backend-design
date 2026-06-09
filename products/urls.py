from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, RegisterView

router = DefaultRouter()
router.register(r"products", ProductViewSet, basename="product")

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
] + router.urls