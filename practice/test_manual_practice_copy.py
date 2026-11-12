import requests


def test_get_objects():
    response = requests.get("https://api.restful-api.dev/objects/", timeout=10) #для чего нужен таймаут, 10 чего?
    
    assert response.status_code == 200
    
    response_data = response.json() #это сериализация? как запомнить когда сериализация, а когда десериализация и почему у них разный синтаксис?
    
    assert isinstance(response_data, list)
    assert len(response_data) > 0 # что значит len?
    
    assert "id" in response_data[0] # почему везде одинаковый индекс?
    assert "name" in response_data[0] 
    assert "data" in response_data[0]
    
    
def test_get_object_by_id():
    url = "https://api.restful-api.dev/objects/7" # стоит ли привести нейминг переменных к единому формату (get_url) или в реальной практике достаочно указывать переменную = url и в рамках одного теста это будет понятно ?
    response = requests.get(url, timeout=10)
    
    assert response.status_code == 200
    
    response_data = response.json()
    
    assert isinstance(response_data["name"], str)# Переведи на русский, что значит функция isinstance
    
    assert response_data["name"].strip() != ""
    assert response_data["id"] == "7"
    assert response_data["data"]["year"] == 2019
    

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
    
    response_data = response.json()
    
    assert "id" in response_data # в чем отличие этого блока проверок ?
    assert isinstance(response_data["id"], str)
    assert response_data["id"]
    
    assert response_data["name"] == "Test Laptop"
    assert response_data["data"]["year"] == 2024
    assert response_data["data"]["price"] == 1500
    assert response_data["data"]["color"] == "Black"
    

def test_update_object():
    url_post = "https://api.restful-api.dev/objects"
    url_put = "https://api.restful-api.dev/objects"
    
    create_payload = { # При вставке ответа с постмана - нарушается форматирование - есть ли комбинация клавиш, которая автоматически расставит верные отступы?
        "name": "Apple MacBook Pro 16",
        "data": {
            "year": 2019,
            "price": 1849.99,
            "CPU model": "Intel Core i9"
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
    
    create_response = requests.post(url_post, json=create_payload, timeout=10)
    
    assert create_response.status_code == 200
    
    create_response_data = create_response.json()
    created_object_id = create_response_data["id"]
    
    update_response = requests.put(f"{url_put}/{created_object_id}", json=update_payload, timeout=10)
    
    assert update_response.status_code == 200 # Может быть стоит писать такую базовую проверку рядом со строчкой выше, без абзаца ?
    
    update_data = update_response.json()
    
    assert update_data["name"] == "Updated Laptop"
    assert update_data["data"] == update_payload["data"]
    assert update_data["id"] == created_object_id
    
    
def test_delete_object():
    url_post = "https://api.restful-api.dev/objects"
    url_get = "https://api.restful-api.dev/objects/{created_object_id}" # почему тут работает подставление переменной без F в начале строки, что значит f ?
    url_delete = "https://api.restful-api.dev/objects/{created_object_id}"
    
    create_payload = {
        "name": "Apple MacBook Pro 16", #Можно ли как-то ставить кавычки, чтобы не нужно было потом пользоваться стрелочками, а писать слева направа код без остановки?
        'data': {
            "year": 2019,
            "price": 1849.99,
            "CPU model": "Intel Core i9"
            }
        }
    create_response = requests.post(url_post, json=create_payload, timeout=10)
    
    assert create_response.status_code == 200
    
    create_response_data = create_response.json()
    created_object_id = create_response_data["id"]
    
    response_delete = requests.delete(url_delete, timeout=10)
    assert response_delete.status_code == 200
    
    delete_response_data = response_delete.json()
    assert f"Object with id = {created_object_id} has been deleted" in delete_response_data["message"]
    
    get_response = requests.get(url_get, timeout=10)
    assert get_response.status_code == 404
    
    #Как вообще лучше писать такие тесты - сверху вниз или есть лучше писать базовую структуру, а потом дописывать ?
        
        
    
    
    
    
    
    
    
    
