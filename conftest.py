import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken

from crops.models import Crop, CropCategory


@pytest.fixture
def api_client():
	return APIClient()


@pytest.fixture
def user(db):
	return User.objects.create_user(
		username="testuser",
		email="test@example.com",
		password="testpass123",
	)


@pytest.fixture
def auth_client(api_client, user):
	token = RefreshToken.for_user(user)
	api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {token.access_token}")
	return api_client


@pytest.fixture
def category(db):
	return CropCategory.objects.create(
		name="Test",
		description="Test crops",
	)


@pytest.fixture
def crop(category):
	return Crop.objects.create(
		name="Test",
		scientific_name="Test1 test2",
		category=category,
		description="Tester",
		growth_duration_days=120,
		water_requirements="medium",
	)
