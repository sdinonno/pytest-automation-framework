import pytest

from helper.helper import FileClass

PRODUCT_LIST = FileClass.get_property_from_file("PRODUCTS_LIST")
SEARCH_PRODUCT = FileClass.get_property_from_file("SEARCH")

pytestmark = [pytest.mark.api, pytest.mark.products]


def test_get_all_products_list(api_client):
    response = api_client.get(PRODUCT_LIST)
    body = response.json()

    assert response.status_code == 200
    assert body["responseCode"] == 200
    assert body["products"], "List of products is empty."


def test_post_should_not_be_supported_on_product_list(api_client):
    response = api_client.post(PRODUCT_LIST)
    body = response.json()

    assert response.status_code == 200
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."


def test_post_search_product_missing_param(api_client):
    response = api_client.post(SEARCH_PRODUCT)
    body = response.json()

    assert response.status_code == 200
    assert body["responseCode"] == 400
    assert body["message"] == "Bad request, search_product parameter is missing in POST request."
