import pytest
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user_credentials():
    return {
        "username": "test_user",
        "password": "TestPass123"
    }


@pytest.fixture
def test_user(db, django_user_model, user_credentials):
    return django_user_model.objects.create_user(
        **user_credentials
    )


@pytest.fixture
def authenticated_client(api_client, test_user, user_credentials):
    response = api_client.post(
        "/api/login/",
        user_credentials,
        format="json"
    )

    assert response.status_code == 200

    return api_client