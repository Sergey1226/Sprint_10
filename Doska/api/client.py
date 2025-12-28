import requests
from typing import Optional
from requests_toolbelt.multipart.encoder import MultipartEncoder
from config import BASE_URL, VERIFY_SSL
from api.endpoints import Endpoints


class ApiClient:
    
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.verify = VERIFY_SSL
        self.token: Optional[str] = None
        self.default_headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
    def set_token(self, token: str) -> None:
        self.token = token
        self.default_headers["Authorization"] = f"Bearer {token}"
        
    def clear_token(self) -> None:
        self.token = None
        if "Authorization" in self.default_headers:
            del self.default_headers["Authorization"]
    
    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{endpoint}"        
        headers = self.default_headers.copy()
        if "headers" in kwargs:
            headers.update(kwargs.pop("headers"))
        
        response = self.session.request(method, url, headers=headers, **kwargs)
        return response
    
    def post(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("POST", endpoint, **kwargs)
    
    def get(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("GET", endpoint, **kwargs)
    
    def put(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("PUT", endpoint, **kwargs)
    
    def patch(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("PATCH", endpoint, **kwargs)
    
    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("DELETE", endpoint, **kwargs)
    
    
    def register_user(self, email: str, password: str) -> requests.Response:
        data = {
            "email": email,
            "password": password,
            "submitPassword": password
        }
        return self.post(Endpoints.SIGNUP, json=data)
    
    def login_user(self, email: str, password: str) -> requests.Response:
        data = {
            "email": email,
            "password": password
        }
        return self.post(Endpoints.SIGNIN, json=data)
    
    def create_advertisement(
        self, 
        name: str,
        category: str,
        condition: str,
        city: str,
        description: str,
        price: str
    ) -> requests.Response:
        form_data = {
            "name": name,
            "category": category,
            "condition": condition,
            "city": city,
            "description": description,
            "price": str(price)
        }
        
        multipart_data = MultipartEncoder(fields=form_data)
        
        headers = {
            "Authorization": f"Bearer {self.token}" if self.token else "",
            "Content-Type": multipart_data.content_type
        }
        
        return self.post(Endpoints.CREATE_AD, data=multipart_data, headers=headers)
    
    def delete_advertisement(self, ad_id: int) -> requests.Response:
        endpoint = Endpoints.DELETE_AD.format(id=ad_id)
        return self.delete(endpoint)
    
    def edit_advertisement(
        self,
        ad_id: int,
        **fields
    ) -> requests.Response:
        endpoint = Endpoints.EDIT_AD.format(id=ad_id)
        return self.patch(endpoint, json=fields)