"""
Здесь должен быть создан класс CourierAPIClient.

Требования к классу:
- Конструктор __init__(self, base_url: str, auth_token: str)
- Приватный метод _get_auth_header(self)
- Публичные методы:
  - get_courier_by_id(self, courier_id: int)
  - create_courier(self, data: dict)
  - delete_courier(self, courier_id: int)
"""
import requests

class CourierAPIClient:

  def __init__(self, base_url: str, auth_token: str):
    self.base_url = base_url
    self.auth_token = auth_token

  def _get_auth_header(self):
    """Возвращает заголовок авторизации."""
    if not self.AUTH_TOKEN:
      raise ValueError("AUTH_TOKEN не задан")
    return {"Authorization": f"Bearer {self.AUTH_TOKEN}"}

  def get_courier_by_id(self, courier_id: int):
    """Возвращает заголовок авторизации."""
    url = f"{self.BASE_URL}/couriers/{courier_id}"
    headers = self._get_auth_header()
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

  def create_courier(self, data: dict):
    """Создаёт нового курьера."""
    url = f"{self.BASE_URL}/couriers"
    headers = self._get_auth_header()
    headers["Content-Type"] = "application/json"
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()

  def delete_courier(self, courier_id: int):
    """Удаляет курьера по ID."""
    url = f"{self.BASE_URL}/couriers/{courier_id}"
    headers = self._get_auth_header()
    response = requests.delete(url, headers=headers)
    response.raise_for_status()
    return response.json()  