import pytest
from utils.test_data import STATUS_CODES

class TestAuth:
    
    def test_successful_auth_registered_user(
        self, 
        api_client, 
        registered_user
    ):
        response = api_client.login_user(
            registered_user["email"], 
            registered_user["password"]
        )
        
        assert response.status_code in [200, 201], (
            f"Ожидался статус 200 или 201, получен {response.status_code}. Ответ: {response.text}"
        )
        
        response_data = response.json()
        
        assert "user" in response_data
        assert response_data["user"]["email"] == registered_user["email"]