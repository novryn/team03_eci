from src.utils.endpoints import Endpoints



def test_network_interface_list_success(api_client):
    response = api_client.get(Endpoints.NETWORK_INTERFACE)
    assert response.status_code == 200