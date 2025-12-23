from dotenv import set_key
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from tests.auth.token_manager import TokenManager

ENV_PATH = ".env"


def create_session():
    retry = Retry(
        total=2,
        status_forcelist=[500, 502, 503, 504], 
        allowed_methods=["GET", "POST", "PUT", "DELETE"],
        backoff_factor=0.3,
        raise_on_status=False,
    )

    adapter = HTTPAdapter(max_retries=retry)
    session = requests.Session()
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


session = create_session()


def request_with_auto_refresh(method, url, headers, **kwargs):
    response = session.request(method, url, headers=headers, **kwargs)

    if response.status_code == 403:

        set_key(ENV_PATH, "ECI_ACCESS_TOKEN", "")

        manager = TokenManager()
        new_token = manager.get_token()

        headers["Authorization"] = f"Bearer {new_token}"

        response = session.request(method, url, headers=headers, **kwargs)

    return response





class APIClient:
    def __init__(self, access_token):
        self.base_headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
            "Host": "portal.gov.elice.cloud",
        }

    def get(self, url, **kwargs):
        return request_with_auto_refresh(
            "GET", url, headers=self.base_headers, **kwargs
        )

    def post(self, url, json=None, **kwargs):
        return request_with_auto_refresh(
            "POST", url, headers=self.base_headers, json=json, **kwargs
        )

    def patch(self, url, json=None, **kwargs):
        return request_with_auto_refresh(
            "PATCH", url, headers=self.base_headers, json=json, **kwargs
        )

    def delete(self, url, **kwargs):
        return request_with_auto_refresh(
            "DELETE", url, headers=self.base_headers, **kwargs
        )