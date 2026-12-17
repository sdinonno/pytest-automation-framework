import json
from pathlib import Path

ENDPOINTS_FILE = Path(__file__).resolve().parent.parent / "api" / "endpoints.json"


class FileClass:
    """Reads the API configuration stored in api/endpoints.json."""

    @staticmethod
    def get_property_from_file(name):
        with ENDPOINTS_FILE.open() as json_file:
            data = json.load(json_file)
        if name not in data:
            raise KeyError(f"Property '{name}' not found in {ENDPOINTS_FILE}")
        return data[name]

    @staticmethod
    def build_url(endpoint):
        return FileClass.get_property_from_file("BASE_URL") + endpoint
