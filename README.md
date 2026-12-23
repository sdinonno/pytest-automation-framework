# pytest-automation-framework

[![API tests](https://github.com/sdinonno/pytest-automation-framework/actions/workflows/pytest-automation-framework.yml/badge.svg)](https://github.com/sdinonno/pytest-automation-framework/actions/workflows/pytest-automation-framework.yml)

API test automation framework built with **Python**, **pytest** and **requests**, running against the public [automationexercise.com API](https://automationexercise.com/api_list).

## What it covers

| Endpoint | Scenarios |
|---|---|
| `productsList` | List products, unsupported method (POST) |
| `brandsList` | List brands, unsupported method (PUT) |
| `searchProduct` | Missing `search_product` parameter |
| `verifyLogin` | Valid user, invalid credentials, missing email or password |

> This API always returns HTTP 200 and reports the real status in the `responseCode` field of the body, so every test asserts both.

## Project structure

```
api/                  API client and endpoint configuration
helper/               Configuration reader
tests/integration/    Test cases grouped by resource
conftest.py           Shared fixtures
pytest.ini            pytest settings and markers
.github/workflows/    CI pipeline
```

## Getting started

Requires Python 3.10 or higher.

```bash
git clone https://github.com/sdinonno/pytest-automation-framework.git
cd pytest-automation-framework
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running the tests

```bash
pytest                 # full suite
pytest -m login        # a single area: api, brands, login, products
ruff check .           # lint
```

## Configuration

All variables are optional.

| Variable | Purpose |
|---|---|
| `BASE_URL` | Target API (must end with `/`). Defaults to the value in `api/endpoints.json` |
| `TEST_USER_EMAIL` | Account used by the valid login test |
| `TEST_USER_PASSWORD` | Password for that account |

## Continuous integration

GitHub Actions lints and runs the suite on every push and pull request to `main`, and publishes a JUnit report as a build artifact.
