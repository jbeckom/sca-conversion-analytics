import requests
from src.config import FIELDPULSE_API_KEY, FIELDPULSE_BASE_URL


class FieldPulseClient:
    def __init__(self):
        if not FIELDPULSE_API_KEY:
            raise ValueError("Missing FIELDPULSE_API_KEY in .env")
        
        self.base_url = FIELDPULSE_BASE_URL.rstrip("/")
        self.headers = {
            "x-api-key": FIELDPULSE_API_KEY,
            "Content-Type": "application/json",
        }

    def get(self, endpoint: str, params: dict | None = None):
        url = f"{self.base_url}/{endpoint.lstrip("/")}"
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()
    
    def test_connection(self):
        return self.get("/version")