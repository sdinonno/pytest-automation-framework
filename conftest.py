import os

import pytest

from api.client import APIClient


@pytest.fixture(scope="session")
def api_client():
    client = APIClient(base_url=os.getenv("BASE_URL"))
    yield client
    client.close()


@pytest.fixture(scope="session")
def user_credentials():
    """Demo account on the public practice site. Override it with env variables."""
    return {
        "email": os.getenv("TEST_USER_EMAIL") or "ontopcontract@gmail.com",
        "password": os.getenv("TEST_USER_PASSWORD") or "Admin@123",
    }
