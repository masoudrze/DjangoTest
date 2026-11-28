import pytest
import allure

from tests.helpers.data_loader import load_test_data
from tests.helpers.reporting import (
    set_metadata,
    report_request,
    report_response,
    report_result
)


login_data = load_test_data("login.json")


@allure.feature("Authentication")
@allure.story("Login")
@pytest.mark.integration
@pytest.mark.django_db
@pytest.mark.parametrize(
    "data",
    login_data,
    ids=[case["id"] for case in login_data]
)
def test_login(api_client, test_user, data):

    set_metadata(
        test_id=data["id"],
        title=data["title"],
        severity=data["severity"],
        description=data["title"]
    )

    with allure.step("Send login request"):

        report_request(
            "POST",
            "/api/login/",
            data["payload"]
        )

        response = api_client.post(
            "/api/login/",
            data["payload"],
            format="json"
        )

        report_response(response)

    with allure.step("Validate status code"):

        report_result(
            data["expected_status"],
            response.status_code
        )

        assert response.status_code == data["expected_status"]

    with allure.step("Validate response body"):

        if "expected_body" in data:
            assert response.json() == data["expected_body"]

        if "expected_fields" in data:
            for field in data["expected_fields"]:
                assert field in response.json()