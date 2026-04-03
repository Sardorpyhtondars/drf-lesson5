from django.contrib import admin

from apps.orders.models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """
    Admin configuration for Order.
    list_display: id, user, car, start_date, end_date, status, total_price
    list_filter: status, start_date
    search_fields: user__username, car__brand, car__model
    """
    pass
