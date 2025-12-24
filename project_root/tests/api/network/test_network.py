from src.utils.endpoints import Endpoints
import uuid
from tests.api.network.helpers import NetworkResources, ZONE_ID


def test_nt_001_network_interface_list_success(api_client):
    response = api_client.get(Endpoints.NETWORK_INTERFACE)
    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)

    if not data:
        assert data == []
        return

    required_keys = {"id", "name", "status"}

    for item in data:
        assert isinstance(item, dict)
        assert required_keys.issubset(item.keys())
        assert isinstance(item["status"], str)


def test_nt_002_network_interface_list_without_token(unauthenticated_api_client):
    response = unauthenticated_api_client.get(Endpoints.NETWORK_INTERFACE)
    assert response.status_code == 401

    data = response.json()
    assert isinstance(data, dict)

    assert any(key in data for key in ("message", "error", "detail"))



def test_nt_003_network_interface_list_with_invalid_token(raw_invalid_token_session):
    response = raw_invalid_token_session.get(Endpoints.NETWORK_INTERFACE)

    assert response.status_code in (401, 403)

    data = response.json()
    assert isinstance(data, dict)
    assert any(key in data for key in ("detail", "message", "error"))


def test_nt_004_network_interface_get_by_id(api_client, nic_stack):
    nic_id = nic_stack["nic_id"]

    response = api_client.get(f"{Endpoints.NETWORK_INTERFACE}/{nic_id}")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    assert isinstance(data.get("id"), str)
    assert data.get("id") == nic_id
    assert "status" in data

 

def test_nt_005_network_interface_get_by_id_not_found(api_client):
    random_id = str(uuid.uuid4())

    response = api_client.get(f"{Endpoints.NETWORK_INTERFACE}/{random_id}")

    assert response.status_code in (404, 409)


def test_nt_006_network_interface_create_success(api_client, nic_stack):
    nic_id = nic_stack["nic_id"]

    response = api_client.get(f"{Endpoints.NETWORK_INTERFACE}/{nic_id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == nic_id
    assert "status" in data


def test_nt_007_network_interface_duplicate_name_allowed(duplicate_nic_creator):
    id1 = duplicate_nic_creator("nic-duplicate-test")
    id2 = duplicate_nic_creator("nic-duplicate-test")

    assert id1 != id2



def test_nt_008_network_interface_update_success(api_client, nic_stack):
    nic_id = nic_stack["nic_id"]

    payload = {
        "name": "nic-updated-name"
    }

    patch_resp = api_client.patch(
        f"{Endpoints.NETWORK_INTERFACE}/{nic_id}",
        json=payload,
    )
    assert patch_resp.status_code == 200

    patch_data = patch_resp.json()
    assert patch_data.get("id") == nic_id

    get_resp = api_client.get(
        f"{Endpoints.NETWORK_INTERFACE}/{nic_id}"
    )
    assert get_resp.status_code == 200

    data = get_resp.json()
    assert data["id"] == nic_id
    assert data["name"] == payload["name"]



def test_nt_009_network_interface_delete_success(api_client, subnet_stack):
    subnet_id = subnet_stack["subnet_id"]


    nic_id = NetworkResources.create_network_interface(
        api_client, subnet_id
    )


    delete_resp = api_client.delete(
        f"{Endpoints.NETWORK_INTERFACE}/{nic_id}"
    )
    assert delete_resp.status_code == 200

    data = delete_resp.json()
    assert data["id"] == nic_id
    assert data["status"] == "deleted"


    get_resp = api_client.get(
        f"{Endpoints.NETWORK_INTERFACE}/{nic_id}"
    )
    assert get_resp.status_code == 200
    assert get_resp.json()["status"] == "deleted"



def test_nt_010_subnet_list_success(api_client):
    response = api_client.get(Endpoints.SUBNET)
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)

    if not data:
        assert data == []
        return

    required_keys = {
        "id",
        "name",
        "attached_network_id",
        "purpose",
        "network_gw",
        "status",
    }

    for item in data:
        assert isinstance(item, dict)
        assert required_keys.issubset(item.keys())
        assert isinstance(item["id"], str)
        assert isinstance(item["name"], str)
        assert isinstance(item["attached_network_id"], str)
        assert isinstance(item["purpose"], str)
        assert isinstance(item["network_gw"], str)
        assert isinstance(item["status"], str)




def test_public_ip_create_success(public_ip_stack):
    public_ip_id = public_ip_stack["public_ip_id"]

    assert isinstance(public_ip_id, str)
    assert len(public_ip_id) == 36
    assert public_ip_id.count("-") == 4