import requests


def test_update_object():
    url_post = "https://api.restful-api.dev/objects"
    url_put = "https://api.restful-api.dev/objects/"
    
    payload_post ={
        "name": "Apple MacBook Pro 16",
        "data": {
            "year": 2019,
            "price": 1849.99,
            "CPU model": "Intel Core i9"
            }
            }
    
    payload_put = {
        "name": "Updated Laptop",
        "data": {
            "year": 2025,
            "price": 2000,
            "color": "silver"
            }
        }
    
    response_post = requests.post(url_post, json=payload_post, timeout=10)
    created_id = response_post.json()["id"]

    response_put = requests.put(f"{url_put}/{created_id}", json=payload_put, timeout=10)
    assert response_put.status_code == 200
    
    data = response_put.json()
    assert data["name"] == "Updated Laptop"
    assert data["data"]["year"] == 2017
    assert data["data"]["price"] == 2049.99
    assert data["data"]["color"] == "silver"
    assert data["id"] == created_id