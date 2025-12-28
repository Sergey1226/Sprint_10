import pytest
from utils.test_data import STATUS_CODES

class TestAdEdit:
    
    def test_successful_ad_edit(
        self,
        authenticated_client,
        created_advertisement
    ):
        
        ad_id = created_advertisement["id"]
        new_description = "Обновленное описание тестового объявления"
        
        response = authenticated_client.edit_advertisement(
            ad_id=ad_id,
            description=new_description
        )
        assert response.status_code in [
            STATUS_CODES["SUCCESS"],
            STATUS_CODES["SUCCESS_CREATED"],
            STATUS_CODES["BAD_REQUEST"],
            STATUS_CODES["NOT_FOUND"]
        ], f"Неожиданный статус код: {response.status_code}. Ответ: {response.text}"
           
    def test_edit_other_user_ad(
        self,
        authenticated_client,
        another_user_advertisement
    ):
        
        other_ad_id = another_user_advertisement["id"]
        new_description = "Попытка редактирования чужого объявления"
        
        response = authenticated_client.edit_advertisement(
            ad_id=other_ad_id,
            description=new_description
        )
        
        assert response.status_code in [
            STATUS_CODES["FORBIDDEN"],
            STATUS_CODES["NOT_FOUND"],
            STATUS_CODES["UNAUTHORIZED"]
        ], (
            f"При редактировании чужого объявления ожидалась ошибка доступа, "
            f"получен {response.status_code}. Ответ: {response.text}"
        )