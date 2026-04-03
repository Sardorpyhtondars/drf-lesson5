from django.urls import path

from apps.orders.views import (
    OrderListCreateAPIView,
    OrderDetailAPIView,
    OrderCancelAPIView,
    OrderReturnCarAPIView,
)

app_name = "orders"

urlpatterns = [
    path('', OrderListCreateAPIView.as_view(), name='order-list-create'),
    path('<int:pk>/', OrderDetailAPIView.as_view(), name='order-detail'),
    path('<int:pk>/cancel/', OrderCancelAPIView.as_view(), name='order-cancel'),
    path('<int:pk>/return/', OrderReturnCarAPIView.as_view(), name='order-return'),
]
