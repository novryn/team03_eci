import random
import uuid 

from src.utils.endpoints import Endpoints


ZONE_ID = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"



class NetworkResources():
    @staticmethod
    def create_subnet(api_client, vnet_id):
        resp = api_client.post(
            Endpoints.SUBNET,
            json={
                "name": f"subnet-{uuid.uuid4().hex[:6]}-team03",
                "attached_network_id": vnet_id,
                "network_gw": f"192.168.{random.randint(10, 250)}.1/24",
                "purpose": "virtual_machine",
                "zone_id": ZONE_ID,
            },
        )
        assert resp.status_code == 200, resp.text
        return resp.json()["id"]

    @staticmethod
    def delete_subnet(api_client, subnet_id):
        resp = api_client.delete(f"{Endpoints.SUBNET}/{subnet_id}")
        assert resp.status_code in (200, 204), resp.text

    @staticmethod
    def create_network_interface(api_client, subnet_id):
        resp = api_client.post(
            Endpoints.NETWORK_INTERFACE,
            json={
                "name": f"nic-{uuid.uuid4().hex[:6]}-team03",
                "attached_subnet_id": subnet_id,
                "dr": False,
                "zone_id": ZONE_ID,
            },
        )
        assert resp.status_code == 200, resp.text
        return resp.json()["id"]

    @staticmethod
    def delete_network_interface(api_client, nic_id):
        resp = api_client.delete(f"{Endpoints.NETWORK_INTERFACE}/{nic_id}")
        assert resp.status_code in (200, 204), resp.text


    @staticmethod
    def create_public_ip(api_client, nic_id):
        resp = api_client.post(
            Endpoints.PUBLIC_IP,
            json={
                "zone_id": ZONE_ID,
                "dr": False,
                "ddos": True,
                "tags": {},
            },
        )
        assert resp.status_code == 200, resp.text
        return resp.json()["id"]

    @staticmethod
    def delete_public_ip(api_client, public_ip_id):
        resp = api_client.delete(f"{Endpoints.PUBLIC_IP}/{public_ip_id}")
        assert resp.status_code in (200, 204), resp.text
