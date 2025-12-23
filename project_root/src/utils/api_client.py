from dotenv import set_key
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from tests.auth.token_manager import TokenManager

ENV_PATH = ".env"


def create_session():
    retry = Retry(
        total=2,
        status_forcelist=[500, 502, 503, 504],  # ❗ 인증 제외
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


def api_request(method, url, access_token, **kwargs):
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "Origin": "https://qatrack.elice.io",
        "Referer": "https://qatrack.elice.io/eci/",
        "User-Agent": "Mozilla/5.0",
    }

    return request_with_auto_refresh(
        method,
        url,
        headers=headers,
        **kwargs
    )