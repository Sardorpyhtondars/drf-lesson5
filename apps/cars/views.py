from rest_framework.generics import ListAPIView
from rest_framework.viewsets import ModelViewSet


class CarViewSet(ModelViewSet):
    """Full CRUD for Car model — list, create, retrieve, update, partial_update, destroy."""
    pass


class CategoryListAPIView(ListAPIView):
    """GET /api/v1/cars/categories/ — List all car categories."""
    pass
