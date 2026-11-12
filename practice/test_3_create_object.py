import requests


def test_create_object():
    url = "https://api.restful-api.dev/objects"
    payload = {
        "name": "Test Laptop",
        "data": {
            "year": 2024,
            "price": 1500,
            "color": "Black"
        }
    }

    response = requests.post(url, json=payload, timeout=10)

    assert response.status_code == 200

    data = response.json()

    assert "id" in data
    assert data["id"] != ""
    assert isinstance("id", str)
    assert data["name"] == "Test Laptop"
    assert data["data"]["year"] == 2024
    assert data["data"]["price"] == 1500
    assert data["data"]["color"] == "Black"