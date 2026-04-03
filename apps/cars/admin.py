from django.contrib import admin

from apps.cars.models import Category, Car


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    Admin configuration for Category.
    list_display: name, created_at
    search_fields: name
    """
    pass


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    """
    Admin configuration for Car.
    list_display: brand, model, year, daily_rate, is_available, category
    list_filter: category, is_available, transmission, fuel_type
    search_fields: brand, model, license_plate
    """
    pass
