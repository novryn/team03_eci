import requests

BASE_URL = "https://portal.gov.elice.cloud/api"

def test_network_interface_list_success(access_token):
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }

    response = requests.get(
        f"{BASE_URL}/user/resource/network/network_interface",
        headers=headers
    )

    assert response.status_code == 200