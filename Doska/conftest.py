import pytest
from api.client import ApiClient
from utils.generators import generate_unique_email, generate_ad_data
from config import DEFAULT_PASSWORD

@pytest.fixture
def api_client():
    client = ApiClient()
    yield client
    client.clear_token()


@pytest.fixture
def unique_email():
    return generate_unique_email()


@pytest.fixture
def test_password():
    return DEFAULT_PASSWORD

@pytest.fixture
def registered_user(api_client, unique_email, test_password):
    response = api_client.register_user(unique_email, test_password)
    
    assert response.status_code == 201, (
        f"Ошибка регистрации пользователя. "
        f"Status: {response.status_code}, Response: {response.text}"
    )
    
    response_data = response.json()
    
    return {
        "email": unique_email,
        "password": test_password,
        "id": response_data["user"]["id"],
        "token": response_data["access_token"]["access_token"]
    }


@pytest.fixture
def authenticated_client(api_client, registered_user):
    api_client.set_token(registered_user["token"])
    return api_client


@pytest.fixture
def another_user(api_client):
    email = generate_unique_email("another")
    password = "AnotherPassword123!"
    
    response = api_client.register_user(email, password)
    assert response.status_code == 201
    
    response_data = response.json()
    
    return {
        "email": email,
        "password": password,
        "id": response_data["user"]["id"],
        "token": response_data["access_token"]["access_token"]
    }


@pytest.fixture
def another_authenticated_client(api_client, another_user):
    api_client.set_token(another_user["token"])
    return api_client

@pytest.fixture
def created_advertisement(authenticated_client):
    ad_data = generate_ad_data()
    
    response = authenticated_client.create_advertisement(
        name=ad_data["name"],
        category=ad_data["category"],
        condition=ad_data["condition"],
        city=ad_data["city"],
        description=ad_data["description"],
        price=ad_data["price"]
    )
    
    assert response.status_code == 201, (
        f"Ошибка создания объявления. "
        f"Status: {response.status_code}, Response: {response.text}"
    )
    
    ad_info = response.json()
    
    return {
        "id": ad_info["id"],
        "name": ad_info["name"],
        "category": ad_info["category"],
        "condition": ad_info["condition"],
        "city": ad_info["city"],
        "description": ad_info["description"],
        "price": ad_info["price"],
        "owner": ad_info["owner"]
    }

@pytest.fixture
def another_user_advertisement(another_authenticated_client):
    ad_data = generate_ad_data()
    
    response = another_authenticated_client.create_advertisement(
        name=ad_data["name"],
        category=ad_data["category"],
        condition=ad_data["condition"],
        city=ad_data["city"],
        description=ad_data["description"],
        price=ad_data["price"]
    )
    
    assert response.status_code == 201
    
    ad_info = response.json()
    
    return {
        "id": ad_info["id"],
        "owner": ad_info["owner"],
        "name": ad_info["name"]
    }