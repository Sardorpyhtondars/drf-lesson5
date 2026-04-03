from rest_framework import serializers


class CategorySerializer(serializers.ModelSerializer):
    """Serializes car categories."""
    pass


class CarListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for car list views."""
    pass


class CarDetailSerializer(serializers.ModelSerializer):
    """Full serializer for car detail view."""
    pass


class CarCreateUpdateSerializer(serializers.ModelSerializer):
    """Validates input for car creation and update."""
    pass
