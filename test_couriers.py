"""
Тесты для процедурных хелперов из helpers.py.
Необъодимо переписать их под использование класса CourierAPIClient.
"""
import pytest
import requests
from helpers import get_courier_by_id, create_courier, delete_courier

from api_client import CourierAPIClient

#@pytest.fixture
#def new_courier_data():
#    """Данные для создания нового курьера."""
#    return {
#        "first_name": "Мария",
#        "last_name": "Сидорова",
#        "phone": "+79997654321"
#    }

@pytest.fixture
def client():
    return CourierAPIClient(
        base_url=["BASE_URL"],
        auth_token=["AUTH_TOKEN"],
    )

@pytest.mark.usefixtures("fake_server")
class TestCourierHelpers:
    """Тесты для процедурных хелперов."""

    def test_get_courier_by_id(client):
        """Получение курьера с id=1 (зашит в fake_api)."""
        courier = get_courier_by_id(1)
        assert courier["id"] == 1
        assert courier["first_name"] == "Иван"

    def test_create_courier(client, new_courier_data):
        """Создание нового курьера."""
        result = create_courier(new_courier_data)
        assert "id" in result
        assert result["first_name"] == "Мария"

    def test_get_nonexistent_courier_raises(client):
        """Запрос несуществующего курьера вызывает ошибку 404."""
        with pytest.raises(requests.exceptions.HTTPError):
            get_courier_by_id(99999)

    def test_delete_courier(client):
        """Удаление курьера с id=2 (зашит в fake_api)."""
        result = delete_courier(2)
        assert result == {"status": "deleted"}