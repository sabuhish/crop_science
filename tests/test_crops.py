import pytest
from django.urls import reverse

from crops.models import Crop


@pytest.mark.django_db
class TestCropCategoryEndpoints:
	def test_list_categories(self, auth_client, category):
		url = reverse("category-list")
		response = auth_client.get(url)
		assert response.status_code == 200
		assert len(response.data["results"]) == 1

	def test_create_category(self, auth_client):
		url = reverse("category-list")
		data = {"name": "Legumes", "description": "Legume crops"}
		response = auth_client.post(url, data)
		assert response.status_code == 201
		assert response.data["name"] == "Legumes"

	def test_unauthenticated_access_denied(self, api_client):
		url = reverse("category-list")
		response = api_client.get(url)
		assert response.status_code == 401


@pytest.mark.django_db
class TestCropEndpoints:
	def test_list_crops(self, auth_client, crop):
		url = reverse("crop-list")
		response = auth_client.get(url)
		assert response.status_code == 200
		assert len(response.data["results"]) == 1

	def test_create_crop(self, auth_client, category):
		url = reverse("crop-list")
		data = {
			"name": "Corn",
			"scientific_name": "Zea mays",
			"category_id": category.id,
			"growth_duration_days": 90,
			"water_requirements": "high",
		}
		response = auth_client.post(url, data)
		assert response.status_code == 201
		assert response.data["name"] == "Corn"

	def test_retrieve_crop_detail(self, auth_client, crop):
		url = reverse("crop-detail", args=[crop.id])
		response = auth_client.get(url)
		assert response.status_code == 200
		assert response.data["name"] == "Test"
		assert response.data["category"]["name"] == "Test"

	def test_filter_crops_by_water_requirements(self, auth_client, crop):
		url = reverse("crop-list")
		response = auth_client.get(url, {"water_requirements": "medium"})
		assert response.status_code == 200
		assert len(response.data["results"]) == 1

		response = auth_client.get(url, {"water_requirements": "high"})
		assert len(response.data["results"]) == 0

	def test_search_crops_by_name(self, auth_client, crop):
		url = reverse("crop-list")
		response = auth_client.get(url, {"search": "Test"})
		assert response.status_code == 200
		assert len(response.data["results"]) == 1

		response = auth_client.get(url, {"search": "Nonexistent"})
		assert len(response.data["results"]) == 0

	def test_delete_crop(self, auth_client, crop):
		url = reverse("crop-detail", args=[crop.id])
		response = auth_client.delete(url)
		assert response.status_code == 204
		assert Crop.objects.count() == 0
