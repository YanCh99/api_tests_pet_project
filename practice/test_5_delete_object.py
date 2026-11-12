import requests


def test_delete_object():
    url_post = "https://api.restful-api.dev/objects"
    url_get = "https://api.restful-api.dev/objects/" # Нужно ли оставлять слеш ?
    url_delete = "https://api.restful-api.dev/objects"
    
    payload_post = {
        "name": "Apple MacBook Pro 16",
        "data": {
            "year": 2019,
            "price": 1849.99,
            "CPU model": "Intel Core i9"
            }
        }
    
    response_post = requests.post(url_post, json=payload_post, timeout=10)
    created_id = response_post.json()["id"]
    
    assert response_post.status_code == 200
    
    response_delete = requests.delete(f"{url_delete}/{created_id}", timeout=10)
    assert response_delete.status_code == 200
    
    data_delete = response_delete.json()
    assert f"{created_id} has been deleted" in data_delete["message"]
    
    response_get = requests.get(url_get, timeout=10)
    assert response_get != 200 # правильно ли так проверять или лучше привзяываться к статус-коду ошибки ?
    
    
    