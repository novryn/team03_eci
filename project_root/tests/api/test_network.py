import requests
from src.utils.api_client import api_request

BASE_URL = "https://portal.gov.elice.cloud/api"

def test_network_interface_list_success(access_token):
    response = api_request(
        "GET",
        f"{BASE_URL}/user/resource/network/network_interface",
        access_token
    )

    assert response.status_code == 200