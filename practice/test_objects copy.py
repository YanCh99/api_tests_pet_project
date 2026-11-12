import requests


def test_get_objects(): # Получение коллекции #название теста должно описывать действие и объект проверки.
    response = requests.get("https://api.restful-api.dev/objects/", timeout=10)
    assert response.status_code == 200
    
    response_data = response.json() # метод, который преобразует JSON из ответа в Python-объект
    
    assert isinstance(response_data, list) 
    assert len(response_data) > 0 # от англ. length - длинна
    
    assert "id" in response_data[0] # Обращение к перому объекту списка по индексу. 
    assert "data" in response_data[0]
    #Когда значение нужно брать в кавычки, а когда просто писать цифру ?
    # Можно Добавить вывод ответа сервера print(response.status_code)


def test_get_object_by_id():
    url = "https://api.restful-api.dev/objects/7" #общепринятый стандарт? когда в тесте один URL
    response = requests.get(url, timeout=10) # 10 секунд, если не поставить тайм аут, то тест будет ждать ответа вечно при неработающем сервере
    assert response.status_code == 200
    
    response_data = response.json() # Это ДЕСЕРИАЛИЗАЦИЯ. Приобразовать json от сервера в объект пайтон. Теперь обращаться к значениям можно через ключи.
    
    assert isinstance(response_data["name"], str) #Проверь, что значение по ключу "name" является строкой (str)».
    
    assert response_data["name"].strip() != "" #strip() - встроенный строковый метод Python, который удаляет пробельные символы в начале и конце строки.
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

    assert "id" in response_data #проверяет само наличие ключа в словаре.
    assert isinstance(response_data["id"], str)# проверяет тип данных.
    assert response_data["id"] # проверяет, что строка не пустая

    assert response_data["name"] == "Test Laptop"
    assert response_data["data"]["year"] == 2024
    assert response_data["data"]["price"] == 1500
    assert response_data["data"]["color"] == "Black"


def test_update_object():
    url_post = "https://api.restful-api.dev/objects"
    url_put = "https://api.restful-api.dev/objects"
    
    create_payload = {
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

    update_response = requests.put(f"{url_put}/{created_object_id}", json=update_payload, timeout=10) #а - Форматированная строка дает команду Python: «найди внутри текста фигурные скобки {...} и замени их на значение одноименной переменной
    assert update_response.status_code == 200
    
    update_data = update_response.json()
    
    assert update_data["name"] == "Updated Laptop"
    assert update_data["data"] == update_payload["data"]
    assert update_data["id"] == created_object_id

    # Необходимо предусмотреть удаление тестовых данны
    
    
def test_delete_object():
    create_url = "https://api.restful-api.dev/objects"
    delete_url = "https://api.restful-api.dev/objects"
    get_url = "https://api.restful-api.dev/objects" # Нужно ли оставлять слеш ?
    
    create_payload = {
        "name": "Apple MacBook Pro 16",
        "data": {
    "year": 2019,
            "price": 1849.99,
            "CPU model": "Intel Core i9"
            }
        }
    
    create_response = requests.post(create_url, json=create_payload, timeout=10)
    assert create_response.status_code == 200
    
    created_object_id = create_response.json()["id"]

    response_delete = requests.delete(f"{delete_url}/{created_object_id}", timeout=10)
    assert response_delete.status_code == 200
    
    delete_response_data = response_delete.json()
    assert f"Object with id = {created_object_id} has been deleted" in delete_response_data["message"]
    
    get_response = requests.get(f"{get_url}/{created_object_id}", timeout=10)
    assert get_response.status_code == 404 #такая проверка соответствует REST-семантике
    
    
    # Подготовка -> Действие -> базовые асерты (+запуск) -> расширяем асерты