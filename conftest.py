import pytest

from client.api_client import APIClient
from data import get_object_payload_create


@pytest.fixture
def api_client():
    client = APIClient()
    try:
        yield client
    finally:
        client.close()


@pytest.fixture
def create_object(api_client):
    created_ids = []

    def create(payload):
        response = api_client.post("/objects", json=payload)
        assert response.status_code == 200
        response_data = response.json()
        created_ids.append(response_data["id"])
        return response_data

    yield create

    for object_id in created_ids:
        response = api_client.delete(f"/objects/{object_id}")
        assert response.status_code in (200, 404)


@pytest.fixture
def created_object(create_object):
    return create_object(get_object_payload_create())
