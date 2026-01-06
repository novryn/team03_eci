import pytest
import time
from src.utils.endpoints import Endpoints
from datetime import datetime, timezone, timedelta

def get_common_metric_params(minutes_ago=60):

    now = datetime.now(timezone.utc)
    past = now - timedelta(minutes=minutes_ago)
    
    return {
        "created_min": past.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "created_max": now.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "created_min_op": "ge",
        "created_max_op": "le",
        "agg": "avg",
        "agg_time_window": 3600
    }


def wait_for_status(api_client, url, target_status, timeout=120, interval=3):
    start_time = time.time()
    while time.time() - start_time < timeout:
        response = api_client.get(url)
        if response.status_code == 200:
            data = response.json()
            data = data[0] if isinstance(data, list) else data
            
            if data.get('status') == target_status:
                return data
        time.sleep(interval)
    raise TimeoutError(f"상태 변경 대기 시간 초과: {url}")


def wait_for_resource_deletion(api_client, url, timeout=60, interval=3):

    start_time = time.time()
    while time.time() - start_time < timeout:
        response = api_client.get(url)
        if response.status_code == 404:
            return True
        try:
            res_data = response.json()
            if res_data.get('status') == 'deleted' or res_data.get('deleted') is not None:
                return True
        except Exception:
            raise
        
        time.sleep(interval)
    raise TimeoutError(f"리소스 삭제 대기 시간 초과: {url}")


@pytest.fixture(scope="module")
def create_resources(api_client):
    resources = {
        "vnet_id": None,
        "subnet_id": None,
        "pip_id": None,
        "storage_id": None,
        "nic_id": None,
        "vm_id": None
    }
    zone_uuid = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        
    
    vnet_payload = {
            "name": "team03-test",
            "zone_id": zone_uuid,
            "network_cidr": "192.168.0.0/16"
    }
    vnet_res = api_client.post(f"{Endpoints.VIRTUAL_NETWORK}", json=vnet_payload)
    if vnet_res.status_code in [200, 201]: 
        resources['vnet_id'] = vnet_res.json().get('id')

    subnet_payload = {
            "name": "team3-subnet-test",
            "attached_network_id": resources['vnet_id'],
            "zone_id": zone_uuid,
            "network_gw": "192.168.0.1/24",  
            "purpose": "virtual_machine",
            "dr": False     
        }
    subnet_res = api_client.post(f"{Endpoints.SUBNET}", json=subnet_payload)
    if subnet_res.status_code in [200, 201]:
            resources['subnet_id'] = subnet_res.json().get('id')

    pip_payload = {
            "zone_id": zone_uuid,
            "dr": False,
            "tags": {}
        }
    pip_res = api_client.post(f"{Endpoints.PUBLIC_IP}", json=pip_payload)
    if pip_res.status_code in [200, 201]:
            resources['pip_id'] = pip_res.json().get('id')

    storage_payload = {
            "name": "team03-storage",
            "zone_id": zone_uuid,
            "image_id": "9e6454a3-8e45-4f8c-89e7-2b156b239898",
            "size_gib": 30,
            "snapshot_id": None,
            "dr": False,
            "tags": {}
        }
    storage_res = api_client.post(f"{Endpoints.BLOCK_STORAGE}", json=storage_payload)
    if storage_res.status_code in [200, 201]:
            resources['storage_id'] = storage_res.json().get('id')

    nic_payload = {
            "name": "nic-team03-test",
            "zone_id": zone_uuid,
            "attached_subnet_id": resources['subnet_id'],
            "dr": False,
            "tags": {}
        }
    nic_res = api_client.post(f"{Endpoints.NETWORK_INTERFACE}", json=nic_payload)
    if nic_res.status_code in [200, 201]:
            resources['nic_id'] = nic_res.json().get('id')

    return resources


@pytest.fixture(scope="module")
def resources_cleanup(api_client, create_resources):
    resources = create_resources

    yield resources

    try:
        if resources.get('vm_id'):
            vm_url = f"{Endpoints.VIRTUAL_MACHINE}/{resources['vm_id']}"

            if resources.get('nic_id'):
                api_client.patch(f"{Endpoints.NETWORK_INTERFACE}/{resources['nic_id']}", 
                                 json={"attached_machine_id": None})
                         
            if resources.get('storage_id'):
                api_client.patch(f"{Endpoints.BLOCK_STORAGE}/{resources['storage_id']}", 
                                 json={"attached_machine_id": None})
                
            del_res = api_client.delete(vm_url, params={"agreement": True})
            if del_res.status_code in [200, 202, 204]:
                wait_for_resource_deletion(api_client, vm_url, timeout=180)
                print("✅ VM 삭제 완료")
            else:
                print(f"❌ VM 삭제 최종 실패: {del_res.text}")
       
        if resources.get('storage_id'):
            storage_url = f"{Endpoints.BLOCK_STORAGE}/{resources['storage_id']}"
            api_client.delete(storage_url)
            wait_for_resource_deletion(api_client, storage_url)
            print("✅ 스토리지 삭제 완료")

        if resources.get('pip_id'):
            pip_url = f"{Endpoints.PUBLIC_IP}/{resources['pip_id']}"
            api_client.delete(pip_url)
            wait_for_resource_deletion(api_client, pip_url)
            print("✅ 공인 IP 삭제 완료")

        if resources.get('nic_id'):
            nic_url = f"{Endpoints.NETWORK_INTERFACE}/{resources['nic_id']}"
            api_client.delete(nic_url)
            wait_for_resource_deletion(api_client, nic_url)
            print("✅ NIC 삭제 완료")

        if resources.get('subnet_id'):
            subnet_url = f"{Endpoints.SUBNET}/{resources['subnet_id']}"
            api_client.delete(subnet_url)
            wait_for_resource_deletion(api_client, subnet_url)
            print("✅ 서브넷 삭제 완료")

        if resources.get('vnet_id'):
            vnet_url = f"{Endpoints.VIRTUAL_NETWORK}/{resources['vnet_id']}"
            api_client.delete(vnet_url)
            wait_for_resource_deletion(api_client, vnet_url)
            print("✅ 가상 네트워크 삭제 완료")
    except Exception as e:
        print(f"❌ 삭제 도중 오류 발생: {e}")

@pytest.fixture(scope="module")
def cluster_cleanup(api_client):
    resources = {"cluster_id": None}
    
    yield resources

    if resources.get('cluster_id'):
        cluster_id = resources['cluster_id']
        cluster_url = f"{Endpoints.CLUSTER}/{cluster_id}"
        
        api_client.delete(cluster_url)        
        wait_for_resource_deletion(api_client, cluster_url)
        print("✅ 가상 클러스터 삭제 완료")
