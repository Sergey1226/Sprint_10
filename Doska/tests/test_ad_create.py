import pytest
from utils.test_data import STATUS_CODES
from utils.generators import generate_ad_data


class TestAdCreate:
    
    def test_successful_ad_creation(
        self,
        authenticated_client
    ):
        
        ad_data = generate_ad_data()
        
        response = authenticated_client.create_advertisement(
            name=ad_data["name"],
            category=ad_data["category"],
            condition=ad_data["condition"],
            city=ad_data["city"],
            description=ad_data["description"],
            price=ad_data["price"]
        )
        
        assert response.status_code == STATUS_CODES["SUCCESS_CREATED"], (
            f"Ожидался статус {STATUS_CODES['SUCCESS_CREATED']}, "
            f"получен {response.status_code}. Ответ: {response.text}"
        )
        
        response_data = response.json()
        
        required_fields = ["id", "name", "category", "condition", "city", "description", "price", "owner"]
        for field in required_fields:
            assert field in response_data, f"В ответе отсутствует поле '{field}'"
        
        assert response_data["name"] == ad_data["name"], "Название не совпадает"
        assert response_data["category"] == ad_data["category"], "Категория не совпадает"
        assert response_data["condition"] == ad_data["condition"], "Состояние не совпадает"
        assert response_data["city"] == ad_data["city"], "Город не совпадает"
        assert response_data["description"] == ad_data["description"], "Описание не совпадает"
        
        assert str(response_data["price"]) == str(ad_data["price"]), (
            f"Цена не совпадает. Ожидалось: {ad_data['price']}, Получено: {response_data['price']}"
        )
