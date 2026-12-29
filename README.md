# REST API Test Automation

A Python and pytest project that exercises the public [RESTful API](https://restful-api.dev/) object endpoints.

## Test coverage

| Area | Scenarios |
| --- | --- |
| Read | List all objects, get an existing object, request a missing object |
| Create | Verify the returned ID and payload, parameterize three product payloads |
| Update | Update a temporary object and verify the returned ID and data |
| Delete | Delete a temporary object and verify a subsequent GET returns 404 |

The API client manages a requests session, base URL and timeout. Fixtures create temporary objects and clean up their IDs after a test. Smoke and regression markers allow selective runs.

## Run locally

Use Python 3.11 or newer. From the repository root:

```bash
python -m venv .venv
# Windows PowerShell
.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
python -m pytest --collect-only
python -m pytest
```

The live suite requires internet access and an available demo API. Run `python -m pytest -m smoke` for the smoke subset.

## Project structure

- [api_tests](api_tests) — pytest scenarios
- [client](client) — HTTP client
- [conftest.py](conftest.py) — fixtures and test-data cleanup
- [data.py](data.py) — test payloads
- [config.py](config.py) — API configuration
- [.github/workflows/ci.yml](.github/workflows/ci.yml) — lint, formatting and live tests
- [practice](practice) — earlier learning exercises
