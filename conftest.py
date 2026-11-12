import pytest

from client.api_client import APIClient #Импортируем класс APIClient
from data import get_object_payload_create

@pytest.fixture # Декоратор пайтест, который говорит, что это не обычная функция, а фикстура
def api_client(): # Называем фикстуру с именем api_client
    client = APIClient() # объявляем переменную client и создаем КЛИЕНТА (объект, экземпляр класса)
    
    yield client # Созданный объект (КЛИЕНТ) передается в тест
    
    client.close() # метод из api_client.py, который закрывает сессию
    
@pytest.fixture
def created_object(api_client):
    payload = get_object_payload_create()
    
    response = api_client.post("/objects", json=payload)
    assert response.status_code == 200
    
    created_response_data = response.json()
    
    yield created_response_data
    
    object_id = created_response_data["id"]
    delete_response = api_client.delete(f"/objects/{object_id}")
    
    assert delete_response.status_code == 200