import requests


def test_get_objects():
    response = requests.get("https://api.restful-api.dev/objects", timeout=10)
    assert response.status_code == 200
    
    response_data = response.json()
    
    assert isinstance(response_data, list)
    assert len(response_data) > 0
    
    assert "id" in response_data[0]
    assert "name" in response_data[0]
    assert "data" in response_data[0]
    
    
def test_get_object_by_id():
    url = "https://api.restful-api.dev/objects/7"
    
    response = requests.get(url, timeout=10)
    assert response.status_code == 200
    
    response_data = response.json()
    
    assert isinstance(response_data["name"], str)
    assert response_data["name"].strip() != ""
    assert response_data["id"] == "7"
    assert response_data["data"]["year"] == 2019
    

def test_create_object():
    url = "https://api.restful-api.dev/objects"
    
    payload = {
        "name": "Apple MacBook Pro 16",
        "data": {
            "year": 2019,
            "price": 1849.99,
            "color": "Black"
            }
        }
    
    response = requests.post(url, json=payload, timeout=10)
    assert response.status_code == 200
    
    response_data = response.json()
    
    assert "id" in response_data
    assert isinstance(response_data["id"], str)
    assert response_data["id"]

    
    assert response_data["name"] == "Apple MacBook Pro 16"
    assert response_data["data"]["year"] == 2019
    assert response_data["data"]["price"] == 1849.99
    assert response_data["data"]["color"] == "Black"
    
    
def test_update_object():
    base_url = "https://api.restful-api.dev/objects"
    
    create_payload = {
        "name": "Apple MacBook Pro 16",
        "data": {
            "year": 2019,
            "price": 1849.99,
            "color": "Black"
            }
        }
    
    update_payload = {
        "name": "Updated Laptop",
        "data": {
            "year": 2025,
            "price": 2000,
            "color": "silver"
            }
        }
    
    create_response = requests.post(base_url, json=create_payload, timeout=10)
    assert create_response.status_code == 200
    
    create_respons_data = create_response.json()
    created_id = create_respons_data["id"]
    
    update_response = requests.put(f"{base_url}/{created_id}", json=update_payload, timeout=10)
    assert update_response.status_code == 200
    
    update_response_data = update_response.json()
    
    assert update_response_data["name"] == "Updated Laptop"
    assert update_response_data["data"] == update_payload["data"]
    assert update_response_data["id"] == created_id
    

def test_delete_object():
    create_url = "https://api.restful-api.dev/objects"
    delete_url = "https://api.restful-api.dev/objects"
    get_url = "https://api.restful-api.dev/objects"
    
    create_payload = {
        "name": "Apple MacBook Pro 16",
        "data": {
            "year": 2019,
            "price": 1849.99,
            "color": "Black"
            }
        }
    
    create_response = requests.post(create_url, json=create_payload, timeout=10)
    assert create_response.status_code == 200
    
    created_response_data = create_response.json()
    created_id = created_response_data["id"]
    
    delete_response = requests.delete(f"{delete_url}/{created_id}", timeout=10)
    assert delete_response.status_code == 200
    
    delete_response_data = delete_response.json()
    
    assert f"Object with id = {created_id} has been deleted." in delete_response_data["message"]
    
    get_response = requests.get(f"{get_url}/{created_id}", timeout=10)
    assert get_response.status_code == 404
    
    
    
    
    
    
    
    