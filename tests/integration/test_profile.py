import pytest


@pytest.mark.integration
@pytest.mark.django_db
def test_profile_authenticated_user(authenticated_client, test_user):

    response = authenticated_client.get("/api/profile/")

    assert response.status_code == 200
    assert response.json() == {
        "id": test_user.id,
        "username": test_user.username
    }


@pytest.mark.integration
@pytest.mark.django_db
def test_profile_unauthenticated_user(api_client):

    response = api_client.get("/api/profile/")

    assert response.status_code == 403


@pytest.mark.integration
@pytest.mark.django_db
def test_profile_after_logout(authenticated_client):

    response = authenticated_client.post("/api/logout/")
    assert response.status_code == 200

    response = authenticated_client.get("/api/profile/")
    assert response.status_code == 403


@pytest.mark.integration
@pytest.mark.django_db
def test_authentication_lifecycle(
    api_client, test_user, user_credentials
):

    response = api_client.get("/api/profile/")
    assert response.status_code == 403

    response = api_client.post(
        "/api/login/",
        user_credentials,
        format="json"
    )
    assert response.status_code == 200
    assert "_auth_user_id" in api_client.session

    response = api_client.get("/api/profile/")
    assert response.status_code == 200

    response = api_client.post("/api/logout/")
    assert response.status_code == 200
    assert "_auth_user_id" not in api_client.session

    response = api_client.get("/api/profile/")
    assert response.status_code == 403