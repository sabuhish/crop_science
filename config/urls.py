from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.routers import DefaultRouter

from crops.views import CropCategoryViewSet, CropViewSet

router = DefaultRouter(trailing_slash=False)
router.register(r"api/crops", CropViewSet, basename="crop")
router.register(
	r"api/crop-categories", CropCategoryViewSet, basename="category"
)

urlpatterns = [
	path("admin/", admin.site.urls),
	path("api/auth/", include("authentication.urls")),
	path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
	path(
		"api/docs/",
		SpectacularSwaggerView.as_view(url_name="schema"),
		name="swagger-ui",
	),
] + router.urls
