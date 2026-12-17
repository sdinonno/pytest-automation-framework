import requests

from helper.helper import FileClass

DEFAULT_TIMEOUT = 15


class APIClient:
    """Thin wrapper around requests for the automationexercise.com API."""

    def __init__(self, base_url=None, timeout=DEFAULT_TIMEOUT):
        self.base_url = base_url or FileClass.get_property_from_file("BASE_URL")
        self.timeout = timeout
        self.session = requests.Session()

    def request(self, method, endpoint, **kwargs):
        kwargs.setdefault("timeout", self.timeout)
        return self.session.request(method, self.base_url + endpoint, **kwargs)

    def get(self, endpoint, params=None):
        return self.request("GET", endpoint, params=params)

    def post(self, endpoint, data=None, json=None):
        return self.request("POST", endpoint, data=data, json=json)

    def put(self, endpoint, data=None, json=None):
        return self.request("PUT", endpoint, data=data, json=json)

    def delete(self, endpoint):
        return self.request("DELETE", endpoint)

    def close(self):
        self.session.close()
