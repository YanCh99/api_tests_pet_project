import requests

from config import BASE_URL, TIMEOUT # импортирует две переменные из файла с конфигами


class APIClient(): # создаем класс (описание того как должен работать ОБЪЕКТ). Объединяем все методы, относящиеся к отправке запроса в один компонент
    
    def __init__(self): # метод инит - это конструктор класса, он автоматически выполняется при создании нового ОБЪЕКТА
        self.base_url = BASE_URL.rstrip("/")  #Сохраняем базовый URL внутри объекта. self - это ссылка на конкретный экземпляр класса #rstrip - это строковый метод пайтон, который удаляет слэш в конце строки
        self.timeout = TIMEOUT #Сохраняем установленный в конфигах таймаут. Теперь любой метод апи клиента сможет использовать self.timeout
        self.session = requests.Session() #Создаем объект сессии
        
    def _build_url(self, endpoint): #self, endpoint - аргументы, передаваемые в метод. метод для объединения базового url и эндпоинта. ВНУТРЕННИЙ метод (_buid). Метод - это функция внутри класса, которая связана с его объектами
        return f"{self.base_url}/{endpoint.lstrip("/")}"
    
    def get(self, endpoint, **kwargs): # self - ссылка на текущий объект АпиКлиента, endpoint -путь к ресурсу, **kwargs - дополнительные аргументы
        return self.session.get( # возвращаем объект с типом response
            self._build_url(endpoint),
            timeout = self.timeout, # ?
            **kwargs
        )
    
    def post(self, endpoint, **kwargs):
        return self.session.post(
            self._build_url(endpoint),
            timeout = self.timeout,
            **kwargs
        )
        
    def put(self, endpoint, **kwargs):
        return self.session.put(
            self._build_url(endpoint),
            timeout = self.timeout,
            **kwargs
        )
        
    def delete(self, endpoint, **kwargs):
        return self.session.delete(
            self._build_url(endpoint),
            timeout = self.timeout,
            **kwargs
        )
    
    def close(self): # Метод, который закрывает HTTP сессию
        self.session.close()