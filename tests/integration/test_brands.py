import pytest

from helper.helper import FileClass

BRANDS = FileClass.get_property_from_file("BRANDS")

pytestmark = [pytest.mark.api, pytest.mark.brands]


def test_get_all_brands_list(api_client):
    response = api_client.get(BRANDS)
    body = response.json()

    assert response.status_code == 200
    assert body["responseCode"] == 200
    assert body["brands"], "List of brands is empty."


def test_put_all_brands_list(api_client):
    response = api_client.put(BRANDS)
    body = response.json()

    # The API always answers HTTP 200; the real status travels in responseCode.
    assert response.status_code == 200
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."
