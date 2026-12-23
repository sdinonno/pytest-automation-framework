import pytest

from helper.helper import FileClass

LOGIN = FileClass.get_property_from_file("LOGIN")

pytestmark = [pytest.mark.api, pytest.mark.login]

MISSING_PARAMETER = "Bad request, email or password parameter is missing in POST request."


@pytest.mark.parametrize(
    "payload",
    [{"email": "sofiditest1@gmail.com"}, {"password": "Admin123"}],
    ids=["missing-password", "missing-email"],
)
def test_post_login_without_parameter(api_client, payload):
    response = api_client.post(LOGIN, data=payload)
    body = response.json()

    assert response.status_code == 200
    assert body["responseCode"] == 400
    assert body["message"] == MISSING_PARAMETER


def test_post_login_with_invalid_credentials(api_client):
    response = api_client.post(LOGIN, data={"email": "sofiditest1@gmail.com", "password": "AAAAA"})
    body = response.json()

    assert response.status_code == 200
    assert body["responseCode"] == 404
    assert body["message"] == "User not found!"


def test_post_login_with_valid_details(api_client, user_credentials):
    response = api_client.post(LOGIN, data=user_credentials)
    body = response.json()

    assert response.status_code == 200
    assert body["responseCode"] == 200
    assert body["message"] == "User exists!"
