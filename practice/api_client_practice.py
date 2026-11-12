import requests

from config import BASE_URL, TIMEOUT


class APIClient():
    
    def __init__(self):
        self.base_url = BASE_URL.rstrip("/")
        self.timeout = TIMEOUT
        self.session = requests.Session()
        
    def _build_url(self, endpoint):
        return f"{self.base_url}/{endpoint.lstrip("/")}"
    
    def get(self, endpoint, **kwargs):
        return self.session.get(
            self._build_url(endpoint),
            timeout = self.timeout,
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
    
    def close(self):
        self.session.close()