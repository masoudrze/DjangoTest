import pytest


@pytest.mark.integration
@pytest.mark.django_db
def test_logout_authenticated_user(authenticated_client):

    response = authenticated_client.post("/api/logout/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Logout successful"
    }


@pytest.mark.integration
@pytest.mark.django_db
def test_logout_unauthenticated_user(api_client):

    response = api_client.post("/api/logout/")

    assert response.status_code == 403


@pytest.mark.integration
@pytest.mark.django_db
def test_logout_clears_session(authenticated_client):

    assert "_auth_user_id" in authenticated_client.session

    response = authenticated_client.post("/api/logout/")

    assert response.status_code == 200
    assert "_auth_user_id" not in authenticated_client.session


@pytest.mark.integration
@pytest.mark.django_db
def test_logout_twice(authenticated_client):

    first_response = authenticated_client.post("/api/logout/")
    assert first_response.status_code == 200

    second_response = authenticated_client.post("/api/logout/")
    assert second_response.status_code == 403