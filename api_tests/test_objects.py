import pytest

from data import get_object_payload_create, get_object_payload_for_update


@pytest.mark.regression
def test_negative_get_object_by_id(api_client):
    response = api_client.get("/objects/random_id")
    assert response.status_code == 404


@pytest.mark.regression
@pytest.mark.parametrize(
    "payload",
    [
        {
            "name": "Apple MacBook Pro 16",
            "data": {"year": 2019, "price": 1849.99, "CPU model": "Intel Core i9"},
        },
        {
            "name": "Apple iPhone 12 Pro Max",
            "data": {"year": 2019, "price": 1849.99, "CPU model": "Intel Core i9"},
        },
        {
            "name": "Samsung Galaxy Z Fold2",
            "data": {"year": 2019, "price": 1849.99, "CPU model": "Intel Core i9"},
        },
    ],
)
def test_create_several_objects(create_object, payload):
    response_data = create_object(payload)

    assert response_data["name"] == payload["name"]
    assert response_data["data"] == payload["data"]
    assert isinstance(response_data["id"], str)


@pytest.mark.smoke
@pytest.mark.regression
def test_get_objects(api_client):
    response = api_client.get("/objects")
    assert response.status_code == 200

    response_data = response.json()
    assert isinstance(response_data, list)
    assert len(response_data) > 0
    assert "id" in response_data[0]
    assert "data" in response_data[0]


@pytest.mark.regression
def test_get_object_by_id(api_client):
    response = api_client.get("/objects/7")
    assert response.status_code == 200

    response_data = response.json()
    assert isinstance(response_data["name"], str)
    assert response_data["name"].strip() != ""
    assert response_data["id"] == "7"
    assert response_data["data"]["year"] == 2019


@pytest.mark.smoke
@pytest.mark.regression
def test_create_object(create_object):
    payload = get_object_payload_create()
    response_data = create_object(payload)

    assert "id" in response_data
    assert isinstance(response_data["id"], str)
    assert response_data["id"]
    assert response_data["name"] == payload["name"]
    assert response_data["data"] == payload["data"]


@pytest.mark.regression
def test_update_object(api_client, created_object):
    object_id = created_object["id"]
    payload = get_object_payload_for_update()

    response = api_client.put(f"/objects/{object_id}", json=payload)
    assert response.status_code == 200

    response_data = response.json()
    assert response_data["id"] == object_id
    assert response_data["name"] == payload["name"]
    assert response_data["data"] == payload["data"]


@pytest.mark.regression
def test_delete_object(api_client, created_object):
    object_id = created_object["id"]

    response = api_client.delete(f"/objects/{object_id}")
    assert response.status_code == 200
    assert f"Object with id = {object_id} has been deleted" in response.json()["message"]

    response = api_client.get(f"/objects/{object_id}")
    assert response.status_code == 404
