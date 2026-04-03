from django.db import models


class Category(models.Model):
    """
    Car category / type (e.g., Sedan, SUV, Truck, Luxury, Economy).

    Fields:
    - name: unique category name
    - description: optional text description
    - created_at, updated_at: timestamps
    """
    car_category_name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)



class Brand(models.Model):
    """
    Car category / type (e.g., Sedan, SUV, Truck, Luxury, Economy).

    Fields:
    - name: unique category name
    - description: optional text description
    - created_at, updated_at: timestamps
    """
    car_brand_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)


class CarModel(models.Model):
    """
    Car category / type (e.g., Sedan, SUV, Truck, Luxury, Economy).

    Fields:
    - name: unique category name
    - description: optional text description
    - created_at, updated_at: timestamps
    """
    car_model_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='models')


class Color(models.Model):
    """
    Car color options.

    Fields:
    - name: unique color name (e.g., Red, Blue, Black)
    - hex_code: optional hex code for color representation
    - created_at, updated_at: timestamps
    """
    color_name = models.CharField(max_length=100)
    hex_code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    pass


class Car(models.Model):
    """
    Represents a car available for rental.

    Fields:
    - category: FK → Category
    - model: e.g. Camry, X5 FK → Category
    - color: car color FK → Category
    - year: manufacture year
    - license_plate: unique plate number
    - daily_rate: Decimal rental price per day
    - is_available: boolean availability flag
    - image: car photo (ImageField via Pillow)
    - description: optional details
    - seats: integer number of seats
    - transmission: choices (automatic / manual)
    - fuel_type: choices (petrol / diesel / electric / hybrid)
    - created_at, updated_at: timestamps
    """
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='cars')
    model = models.CharField(max_length=100)
    color = models.ForeignKey(Color, on_delete=models.CASCADE, related_name='cars')
    year = models.IntegerField()
    license_plate = models.CharField(max_length=6)
    daily_rate = models.DecimalField(max_digits=5, decimal_places=2)
    is_available = models.BooleanField()
    image = models.ImageField()
    description = models.TextField()
    seats = models.IntegerField()
    transmission = models.IntegerField()
    fuel_type = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


# hammasi uchun CRUD bolishi kerak