from rest_framework.generics import ListCreateAPIView, RetrieveAPIView, UpdateAPIView


class OrderListCreateAPIView(ListCreateAPIView):
    """GET/POST /api/v1/orders/ — List user's orders or create a new booking."""
    pass


class OrderDetailAPIView(RetrieveAPIView):
    """GET /api/v1/orders/<pk>/ — Retrieve order details."""
    pass


class OrderCancelAPIView(UpdateAPIView):
    """PATCH /api/v1/orders/<pk>/cancel/ — Cancel a pending/confirmed order."""
    pass


class OrderReturnCarAPIView(UpdateAPIView):
    """PATCH /api/v1/orders/<pk>/return/ — Return a rented car, mark order completed."""
    pass
