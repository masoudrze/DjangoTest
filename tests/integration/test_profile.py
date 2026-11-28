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
@allure.story("Profile")
def test_profile_authenticated_user(authenticated_client, test_user):

    set_metadata(
        "TC-PROFILE-001",
        "Get authenticated user profile",
        "critical"
    )

    response = execute_request(
        authenticated_client, "GET", "/api/profile/", 200
    )

    with allure.step("Validate profile data"):

        expected = {
            "id": test_user.id,
            "username": test_user.username
        }

        report_result(expected, response.json())

        assert response.json() == expected


@allure.feature("Authentication")
@allure.story("Profile")
def test_profile_unauthenticated_user(api_client):

    set_metadata(
        "TC-PROFILE-002",
        "Get profile without authentication",
        "critical"
    )

    execute_request(
        api_client, "GET", "/api/profile/", 403
    )


@allure.feature("Authentication")
@allure.story("Profile")
def test_profile_after_logout(authenticated_client):

    set_metadata(
        "TC-PROFILE-003",
        "Access profile after logout",
        "critical"
    )

    execute_request(
        authenticated_client, "POST", "/api/logout/", 200
    )

    execute_request(
        authenticated_client, "GET", "/api/profile/", 403
    )


@allure.feature("Authentication")
@allure.story("Authentication Lifecycle")
def test_authentication_lifecycle(
    api_client, test_user, user_credentials
):

    set_metadata(
        "TC-PROFILE-004",
        "Complete authentication lifecycle",
        "blocker"
    )

    execute_request(
        api_client, "GET", "/api/profile/", 403
    )

    execute_request(
        api_client,
        "POST",
        "/api/login/",
        200,
        user_credentials
    )

    with allure.step("Validate session creation"):

        session_exists = "_auth_user_id" in api_client.session

        report_result(True, session_exists)

        assert session_exists

    execute_request(
        api_client, "GET", "/api/profile/", 200
    )

    execute_request(
        api_client, "POST", "/api/logout/", 200
    )

    with allure.step("Validate session removal"):

        session_exists = "_auth_user_id" in api_client.session

        report_result(False, session_exists)

        assert not session_exists

    execute_request(
        api_client, "GET", "/api/profile/", 403
    )