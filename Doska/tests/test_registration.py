import pytest
from utils.test_data import STATUS_CODES

class TestRegistration:
    
    def test_successful_registration_new_user(
        self, 
        api_client, 
        unique_email, 
        test_password
    ):
        
        response = api_client.register_user(unique_email, test_password)
        
        assert response.status_code == STATUS_CODES["SUCCESS_CREATED"], (
            f"Ожидался статус {STATUS_CODES['SUCCESS_CREATED']}, "
            f"получен {response.status_code}. Ответ: {response.text}"
        )
        
        response_data = response.json()
        assert "user" in response_data
        assert "access_token" in response_data
        assert response_data["user"]["email"] == unique_email
    
    def test_registration_with_existing_email(
        self, 
        api_client, 
        registered_user,
        test_password
    ):
        
        existing_email = registered_user["email"]
        response = api_client.register_user(existing_email, test_password)
        
        assert response.status_code in [
            STATUS_CODES["BAD_REQUEST"], 
            STATUS_CODES["CONFLICT"]
        ], (
            f"Ожидалась ошибка 400 или 409, получен {response.status_code}. "
            f"Ответ: {response.text}"
        )