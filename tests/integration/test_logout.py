import pytest
import allure

from tests.helpers.reporting import (
    set_metadata,
    execute_request,
    report_result
)


pytestmark = [
    pytest.mark.integration,
    pytest.mark.django_db
]


@allure.feature("Authentication")
@allure.story("Logout")
def test_logout_authenticated_user(authenticated_client):

    set_metadata(
        "TC-LOGOUT-001",
        "Logout authenticated user",
        "critical"
    )

    response = execute_request(
        authenticated_client,
        "POST",
        "/api/logout/",
        200
    )

    assert response.json() == {
        "message": "Logout successful"
    }


@allure.feature("Authentication")
@allure.story("Logout")
def test_logout_unauthenticated_user(api_client):

    set_metadata(
        "TC-LOGOUT-002",
        "Logout unauthenticated user"
    )

    execute_request(
        api_client, "POST", "/api/logout/", 403
    )


@allure.feature("Authentication")
@allure.story("Logout")
def test_logout_clears_session(authenticated_client):

    set_metadata(
        "TC-LOGOUT-003",
        "Clear session after logout",
        "critical"
    )

    assert "_auth_user_id" in authenticated_client.session

    execute_request(
        authenticated_client, "POST", "/api/logout/", 200
    )

    with allure.step("Validate session removal"):

        session_exists = (
            "_auth_user_id" in authenticated_client.session
        )

        report_result(False, session_exists)

        assert not session_exists


@allure.feature("Authentication")
@allure.story("Logout")
def test_logout_twice(authenticated_client):

    set_metadata(
        "TC-LOGOUT-004",
        "Logout twice"
    )

    execute_request(
        authenticated_client, "POST", "/api/logout/", 200
    )

    execute_request(
        authenticated_client, "POST", "/api/logout/", 403
    )