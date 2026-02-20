import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestRegistration:
	def test_register_success(self, api_client):
		url = reverse("register")
		data = {
			"username": "testuser",
			"email": "test@example.com",
			"password": "testpass12345",
		}
		response = api_client.post(url, data)
		assert response.status_code == 201
		assert response.data["username"] == "testuser"
		assert "password" not in response.data

	def test_register_duplicate_username(self, api_client, user):
		url = reverse("register")
		data = {
			"username": "testuser",
			"email": "test@example.com",
			"password": "testpass12345",
		}
		response = api_client.post(url, data)
		assert response.status_code == 400


@pytest.mark.django_db
class TestLogin:
	def test_login_success(self, api_client, user):
		url = reverse("login")
		data = {"username": "testuser", "password": "testpass123"}
		response = api_client.post(url, data)
		assert response.status_code == 200
		assert "access" in response.data
		assert "refresh" in response.data

	def test_login_invalid_credentials(self, api_client, user):
		url = reverse("login")
		data = {"username": "testuser", "password": "wrongpass"}
		response = api_client.post(url, data)
		assert response.status_code == 401
