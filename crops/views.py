from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets

from .models import Crop, CropCategory
from .serializers import (
	CropCategorySerializer,
	CropDetailSerializer,
	CropListSerializer,
)


class CropCategoryViewSet(viewsets.ModelViewSet):
	queryset = CropCategory.objects.all()
	serializer_class = CropCategorySerializer
	http_method_names = ["get", "post", "put", "delete", "head", "options"]
	filter_backends = [filters.SearchFilter]
	search_fields = ["name"]


class CropViewSet(viewsets.ModelViewSet):
	http_method_names = ["get", "post", "put", "delete", "head", "options"]
	queryset = Crop.objects.select_related("category").all()
	filter_backends = [
		DjangoFilterBackend,
		filters.SearchFilter,
		filters.OrderingFilter,
	]
	filterset_fields = ["category", "water_requirements"]
	search_fields = ["name", "scientific_name"]
	ordering_fields = ["name", "created_at", "growth_duration_days"]
	ordering = ["name"]

	def get_serializer_class(self):
		if self.action == "list":
			return CropListSerializer
		return CropDetailSerializer
