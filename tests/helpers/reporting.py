import json
import allure


def attach_json(name, data):
    allure.attach(
        json.dumps(data, indent=4, ensure_ascii=False, default=str),
        name=name,
        attachment_type=allure.attachment_type.JSON
    )


def set_metadata(test_id, title, severity="normal", description=""):
    allure.dynamic.id(test_id)
    allure.dynamic.title(f"{test_id} - {title}")
    allure.dynamic.severity(severity)
    allure.dynamic.description(description)
    allure.dynamic.epic("API Integration Testing")


def report_request(method, endpoint, payload=None):
    safe_payload = dict(payload or {})

    if "password" in safe_payload:
        safe_payload["password"] = "********"

    attach_json("Request", {
        "method": method,
        "endpoint": endpoint,
        "payload": safe_payload
    })


def report_response(response):
    attach_json("Response", {
        "status_code": response.status_code,
        "body": response.json()
    })


def report_result(expected, actual):
    attach_json("Test Result", {
        "expected": expected,
        "actual": actual
    })



def execute_request(
    client,
    method,
    endpoint,
    expected_status,
    payload=None
):
    with allure.step(f"{method.upper()} {endpoint}"):

        report_request(method, endpoint, payload)

        request = getattr(client, method.lower())

        kwargs = {}

        if payload is not None:
            kwargs["data"] = payload
            kwargs["format"] = "json"

        response = request(endpoint, **kwargs)

        report_response(response)

        report_result(
            expected_status,
            response.status_code
        )

        assert response.status_code == expected_status

        return response