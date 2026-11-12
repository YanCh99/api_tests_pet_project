"""
Тренировка API-assert'ов: пункты 2, 3, 4, 5, 13, 14, 15, 16, 17.

Сеть не нужна: ответы сервера имитирует класс FakeResponse,
он ведёт себя как response из библиотеки requests.

Запуск:  pytest practice_api_asserts.py -v
Удаляй pytest.skip(...) и пиши assert'ы сам.

Бонус к каждому заданию: измени данные так, чтобы тест должен был упасть,
и убедись, что он действительно падает и сообщение понятное.
"""
from datetime import timedelta

import pytest


class FakeResponse:
    """Имитация ответа requests.Response."""

    def __init__(self, status_code=200, body=None, headers=None, elapsed_ms=120, url="https://api.example.com/test"):
        self.status_code = status_code
        self._body = body if body is not None else {}
        self.headers = headers or {"Content-Type": "application/json; charset=utf-8"}
        self.elapsed = timedelta(milliseconds=elapsed_ms)
        self.url = url

    def json(self):
        return self._body

    @property
    def text(self):
        return str(self._body)


# ---------------------------------------------------------------
# Задание 1 (пункт 2). Статус-код из набора допустимых
# Запрос "создать или обновить" вернул ответ.
# Проверь:
#   - код входит в (200, 201)
#   - код НЕ входит в (500, 502, 503)
# ---------------------------------------------------------------
def test_status_in_set():
    response = FakeResponse(status_code=201, body={"id": 7})
    assert response.status_code in(200, 201)
    assert response.status_code not in (500, 502, 503)


# ---------------------------------------------------------------
# Задание 2 (пункт 3). Assert с сообщением
# Проверь, что status_code == 200, и добавь сообщение, в котором
# будут видны: ожидаемый код, фактический код, URL и тело ответа.
# Сообщение собери через f-строку.
# Затем намеренно поменяй status_code на 500 и посмотри на вывод pytest.
# ---------------------------------------------------------------
def test_status_with_message():
    response = FakeResponse(status_code=200, body={"id": 1, "name": "Alice"}, url="https://api.example.com/users/1")
    response_data = response.json()
    assert response.status_code == 200, f"Waiting for 200, recieved {response.status_code}, url = {response.url}, with body = {response._body}"


# ---------------------------------------------------------------
# Задание 3 (пункт 4). Заголовки
# Проверь:
#   - в Content-Type есть "application/json" (через in)
#   - заголовок "Cache-Control" присутствует в ответе
#   - заголовок X-Request-Id есть и не пустой (через .get)
#   - заголовка "Set-Cookie" в ответе нет
# ---------------------------------------------------------------
def test_headers():
    response = FakeResponse(
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "Cache-Control": "no-store",
            "X-Request-Id": "b7c1f0a2-9d3e-4c55-8a10-2f6e7d9c1a44",
        }
    )
    assert "application/json" in response.headers["Content-Type"]
    assert "Cache-Control" in response.headers
    assert "X-Request-Id" in response.headers
    assert "Set-Cookie" not in response.headers


# ---------------------------------------------------------------
# Задание 4 (пункт 5). Время ответа
# Проверь, что ответ пришёл быстрее 2 секунд.
# Используй response.elapsed.total_seconds().
# Добавь сообщение с фактическим временем (с форматом :.2f).
# ---------------------------------------------------------------
def test_response_time():
    response = FakeResponse(elapsed_ms=450)
    
    assert response.elapsed.total_seconds() < 2, f"Waiting time more than 2 seconds"


# ---------------------------------------------------------------
# Задание 5 (пункт 13). Набор ключей
# Проверь:
#   а) набор ключей ответа в точности равен
#      {"id", "name", "email", "role", "created_at"}
#   б) все ключи из required_keys есть в ответе (лишние допустимы): <=
#   в) лишних ключей нет: разность множеств пуста
# ---------------------------------------------------------------
def test_keys_set():
    data = FakeResponse(
        body={
            "id": 11,
            "name": "Alice",
            "email": "alice@example.com",
            "role": "user",
            "created_at": "2026-11-10T12:00:00Z",
        }
    ).json()
    expected_keys = {"id", "name", "email", "role", "created_at"}
    required_keys = {"id", "email"}
    
    assert set(data.keys()) == expected_keys
    assert required_keys <= set(data.keys())
    assert set(data.keys()) - expected_keys == set()


# ---------------------------------------------------------------
# Задание 6 (пункт 14). all(): условие для каждого элемента
# Запрос: GET /users?status=active&min_age=18
# Проверь:
#   - список не пустой (иначе all() даст ложное "всё хорошо")
#   - у каждого пользователя status == "active"
#   - у каждого пользователя age >= 18
#   - у каждого пользователя есть ключ "email"
#   - у каждого пользователя role входит в ("admin", "user", "guest")
# ---------------------------------------------------------------
def test_all_users_match_filter():
    users = FakeResponse(
        body={
            "items": [
                {"id": 1, "name": "Alice", "email": "alice@example.com", "status": "active", "age": 25, "role": "admin"},
                {"id": 2, "name": "Bob", "email": "bob@example.com", "status": "active", "age": 31, "role": "user"},
                {"id": 3, "name": "Carol", "email": "carol@example.com", "status": "active", "age": 18, "role": "guest"},
            ]
        }
    ).json()["items"]
    assert users
    assert all(user["status"] == "active" for user in users)
    assert all(user["age"] >= 18 for user in users)
    assert all("email" in user for user in users)
    assert all(user["role"] in ("admin", "user", "guest") for user in users)


# ---------------------------------------------------------------
# Задание 7 (пункт 15). any() и поиск элемента
# Ты создал пользователя с email "dave@example.com", потом запросил список.
# Проверь:
#   а) через any: пользователь с таким email есть в списке
#   б) через any/not any: пользователя с id 999 (удалённого) в списке нет
#   в) найди этого пользователя через next(..., None), проверь, что он
#      не None, и что его name == "Dave", а role == "user"
# ---------------------------------------------------------------
def test_created_user_in_list():
    users = FakeResponse(
        body={
            "items": [
                {"id": 1, "name": "Alice", "email": "alice@example.com", "role": "admin"},
                {"id": 2, "name": "Bob", "email": "bob@example.com", "role": "user"},
                {"id": 3, "name": "Dave", "email": "dave@example.com", "role": "user"},
            ]
        }
    ).json()["items"]
    assert any(user["email"] == "dave@example.com" for user in users)


# ---------------------------------------------------------------
# Задание 8 (пункт 16). Уникальность
# Запрошены страница 1 и страница 2 списка заказов.
# Проверь:
#   а) внутри страницы 1 нет повторяющихся id
#   б) объединённый список id обеих страниц не содержит дубликатов
#      (значит, пагинация не отдаёт одни и те же заказы дважды)
# Добавь сообщение, которое при падении показывает все id.
# ---------------------------------------------------------------
def test_pagination_unique_ids():
    page_1 = FakeResponse(body={"items": [{"id": 101}, {"id": 102}, {"id": 103}]}).json()["items"]
    page_2 = FakeResponse(body={"items": [{"id": 104}, {"id": 105}, {"id": 106}]}).json()["items"]
    pytest.skip("TODO: ids = [...], assert len(ids) == len(set(ids)), f'...'")


# ---------------------------------------------------------------
# Задание 9 (пункт 17). Сортировка
# Запрос: GET /products?sort=price&order=asc
# Проверь:
#   а) цены отсортированы по возрастанию
#   б) названия отсортированы по алфавиту
#   в) запрос с order=desc: цены отсортированы по убыванию
#   г) первый элемент имеет минимальную цену, последний максимальную
#      (через min(...) и max(...))
# ---------------------------------------------------------------
def test_sorting():
    asc = FakeResponse(
        body={
            "items": [
                {"name": "Cable", "price": 5.5},
                {"name": "Mouse", "price": 25.0},
                {"name": "Keyboard", "price": 70.0},
                {"name": "Monitor", "price": 300.0},
            ]
        }
    ).json()["items"]
    desc = FakeResponse(
        body={
            "items": [
                {"name": "Monitor", "price": 300.0},
                {"name": "Keyboard", "price": 70.0},
                {"name": "Mouse", "price": 25.0},
                {"name": "Cable", "price": 5.5},
            ]
        }
    ).json()["items"]
    pytest.skip("TODO: prices = [...], assert prices == sorted(prices), ...")