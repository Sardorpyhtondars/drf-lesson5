from django.urls import path, include

app_name = 'v1'

urlpatterns = [
    path('users/', include('apps.users.urls.v1', namespace='users')),
    path('cars/', include('apps.cars.urls.v1', namespace='cars')),
    path('orders/', include('apps.orders.urls.v1', namespace='orders')),
]
