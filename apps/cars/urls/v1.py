from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.cars.views import CarViewSet, CategoryListAPIView

app_name = "cars"

router = DefaultRouter()
router.register('', CarViewSet, basename='car')

urlpatterns = [
    path('categories/', CategoryListAPIView.as_view(), name='category-list'),
    path('', include(router.urls)),
]
