from django.db import models

class Order(models.Model):
    """
    Represents a car rental booking / order.

    Fields:
    - user: FK → User (the renter)
    - car: FK → Car
    - start_date: date rental begins
    - end_date: date rental ends
    - total_price: auto-calculated Decimal (daily_rate × days)
    - status: choices (pending / confirmed / active / completed / cancelled)
    - pickup_location: text
    - dropoff_location: text
    - notes: optional text from user
    - created_at, updated_at: timestamps
    """
    pass
