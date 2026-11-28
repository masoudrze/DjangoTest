import pytest
import allure

from tests.helpers.data_loader import load_test_data
from tests.helpers.reporting import (
    set_metadata,
    execute_request,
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

    response = execute_request(
        client=api_client,
        method="POST",
        endpoint="/api/login/",
        expected_status=data["expected_status"],
        payload=data["payload"]
    )

    with allure.step("Validate response body"):

        if "expected_body" in data:
            report_result(
                data["expected_body"],
                response.json()
            )
            assert response.json() == data["expected_body"]

        if "expected_fields" in data:
            report_result(
                data["expected_fields"],
                list(response.json().keys())
            )

            for field in data["expected_fields"]:
                assert field in response.json()