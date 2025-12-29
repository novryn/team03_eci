import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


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


class APIClient:
    def __init__(self, access_token: str | None):
        self.session = create_session()
        self.access_token = access_token

    def _headers(self):
        headers = {
            "Content-Type": "application/json",
            "Host": "portal.gov.elice.cloud",
        }
        if self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"
        return headers

    def request(self, method, url, **kwargs):
        return self.session.request(
            method, url, headers=self._headers(), **kwargs
        )
    

    def get(self, url, **kwargs):
        return self.request("GET", url, **kwargs)


    def post(self, url, json=None, **kwargs):
        return self.request("POST", url, json=json, **kwargs)


    def patch(self, url, json=None, **kwargs):
        return self.request("PATCH", url, json=json, **kwargs)


    def delete(self, url, **kwargs):
        return self.request("DELETE", url, **kwargs)