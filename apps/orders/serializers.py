from rest_framework import serializers


class OrderCreateSerializer(serializers.ModelSerializer):
    """Validates input for creating a rental order."""
    pass


class OrderListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for listing orders."""
    pass


class OrderDetailSerializer(serializers.ModelSerializer):
    """Full serializer for order detail view."""
    pass


class OrderCancelSerializer(serializers.ModelSerializer):
    """Serializer for order cancellation."""
    pass


class OrderReturnSerializer(serializers.ModelSerializer):
    """Serializer for car return action."""
    pass
