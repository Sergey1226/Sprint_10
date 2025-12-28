import pytest
from utils.test_data import STATUS_CODES


class TestAdDelete:
    
    def test_successful_ad_delete(
        self,
        authenticated_client,
        created_advertisement
    ):
        
        ad_id = created_advertisement["id"]
        
        response = authenticated_client.delete_advertisement(ad_id)
        
        assert response.status_code == STATUS_CODES["SUCCESS"], (
            f"Ожидался статус 200, получен {response.status_code}. "
            f"Ответ: {response.text}"
        )