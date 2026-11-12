import requests


def test_get_scpecific_object():
    url = "https://api.restful-api.dev/objects/7"
    response = requests.get(url, timeout=10)
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == "7"
    assert data["name"] != ""
    assert data["data"]["year"] == 2019