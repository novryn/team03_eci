import pytest
import time
from src.utils.endpoints import Endpoints
from dotenv import load_dotenv
from tests.auth.token_manager import TokenManager
from src.utils.api_client import APIClient
from src.utils.endpoints import Endpoints
import requests

load_dotenv()

@pytest.fixture(scope="session")
def access_token():
    manager = TokenManager()
    return manager.get_token()

@pytest.fixture(scope="session")
def api_client(access_token):
    return APIClient(access_token)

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
        except:
            pass
        
        time.sleep(interval)
    raise TimeoutError(f"리소스 삭제 대기 시간 초과: {url}")

@pytest.fixture(scope="function")
def resource_context(api_client):
    resources = {
        "vnet_id": None,
        "subnet_id": None,
        "pip_id": None,
        "storage_id": None,
        "nic_id": None,
        "vm_id": None
    }
    zone_uuid = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        
    try:
        vnet_payload = {
            "name": "team03-test",
            "zone_id": zone_uuid,
            "network_cidr": "192.168.0.0/16"
        }
        vnet_res = api_client.post(f"{Endpoints.BASE_URL}/user/resource/network/virtual_network", json=vnet_payload)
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
        subnet_res = api_client.post(f"{Endpoints.BASE_URL}/user/resource/network/subnet", json=subnet_payload)
        if subnet_res.status_code in [200, 201]:
            resources['subnet_id'] = subnet_res.json().get('id')

        pip_payload = {
            "zone_id": zone_uuid,
            "dr": False,
            "tags": {}
        }
        pip_res = api_client.post(f"{Endpoints.BASE_URL}/user/resource/network/public_ip", json=pip_payload)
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
        storage_res = api_client.post(f"{Endpoints.BASE_URL}/user/resource/storage/block_storage", json=storage_payload)
        if storage_res.status_code in [200, 201]:
            resources['storage_id'] = storage_res.json().get('id')

        nic_payload = {
            "name": "nic-team03-test",
            "zone_id": zone_uuid,
            "attached_subnet_id": resources['subnet_id'],
            "dr": False,
            "tags": {}
        }
        nic_res = api_client.post(f"{Endpoints.BASE_URL}/user/resource/network/network_interface", json=nic_payload)
        if nic_res.status_code in [200, 201]:
            resources['nic_id'] = nic_res.json().get('id')

        yield resources

    finally:
        print("\n♻️ 리소스 삭제 프로세스 시작...")

        if resources.get('vm_id'):
            vm_url = f"{Endpoints.BASE_URL}/user/resource/compute/virtual_machine/{resources['vm_id']}"
            if resources.get('nic_id'):
                api_client.patch(f"{Endpoints.BASE_URL}/user/resource/network/network_interface/{resources['nic_id']}", 
                                 json={"attached_machine_id": None})
                         
            if resources.get('storage_id'):
                api_client.patch(f"{Endpoints.BASE_URL}/user/resource/storage/block_storage/{resources['storage_id']}", 
                                 json={"attached_machine_id": None})
                
            del_res = api_client.delete(vm_url, params={"agreement": True})
            wait_for_resource_deletion(api_client, vm_url)

            if del_res.status_code in [200, 202, 204]:
                wait_for_resource_deletion(api_client, vm_url, timeout=180)
                print(f"✅ VM 삭제 완료")
            else:
                print(f"❌ VM 삭제 최종 실패: {del_res.text}")
       
        if resources.get('storage_id'):
            storage_url = f"{Endpoints.BASE_URL}/user/resource/storage/block_storage/{resources['storage_id']}"
            api_client.delete(storage_url)
            wait_for_resource_deletion(api_client, storage_url)
            print(f"✅ 스토리지 삭제 완료")

        if resources.get('pip_id'):
            pip_url = f"{Endpoints.BASE_URL}/user/resource/network/public_ip/{resources['pip_id']}"
            api_client.delete(pip_url)
            wait_for_resource_deletion(api_client, pip_url)
            print(f"✅ 공인 IP 삭제 완료")

        if resources.get('nic_id'):
            nic_url = f"{Endpoints.BASE_URL}/user/resource/network/network_interface/{resources['nic_id']}"
            api_client.delete(nic_url)
            wait_for_resource_deletion(api_client, nic_url)
            print(f"✅ NIC 삭제 완료")

        if resources.get('subnet_id'):
            subnet_url = f"{Endpoints.BASE_URL}/user/resource/network/subnet/{resources['subnet_id']}"
            api_client.delete(subnet_url)
            wait_for_resource_deletion(api_client, subnet_url)
            print(f"✅ 서브넷 삭제 완료")

        if resources.get('vnet_id'):
            vnet_url = f"{Endpoints.BASE_URL}/user/resource/network/virtual_network/{resources['vnet_id']}"
            api_client.delete(vnet_url)
            wait_for_resource_deletion(api_client, vnet_url)
            print(f"✅ 가상 네트워크 삭제 완료")
# 단순조회
@pytest.fixture
def get_list(api_client):
    def _get_list(endpoint, params=None):
        response = api_client.get(endpoint, params=params)
        assert response.status_code == 200, "⛔ 상태코드 에러"
        return response.json()
    return _get_list

# 블록스토리지 생성
@pytest.fixture
def create_block_storage(api_client):
    def _create(payload):
        response = api_client.post(
            Endpoints.BLOCK_STORAGE,
            json=payload
        )
        return response
    return _create


# 대기
import time

@pytest.fixture
def wait():
    DEFAULT_TIMEOUT = 60
    DEFAULT_INTERVAL = 3

    def _wait(condition):
        start_time = time.time()

        while time.time() - start_time < DEFAULT_TIMEOUT:
            try:
                if condition():
                    return True
            except Exception:
                pass

            time.sleep(DEFAULT_INTERVAL)

        pytest.fail(
            f"⛔ condition not met within {DEFAULT_TIMEOUT}s"
        )

    return _wait


# 블록스토리지 Patch
@pytest.fixture
def patch_block_storage(api_client):
    """
    블록스토리지 PATCH 요청 처리 픽스처
    - storage_id: 수정할 블록스토리지 UUID
    - attached_machine_id: 연결할 VM UUID
    - PATCH 성공(status_code == 200) 검증 포함
    """
    def _patch(storage_id, attached_machine_id):
        payload = {"attached_machine_id": attached_machine_id}
        response = api_client.patch(
            f"{Endpoints.BLOCK_STORAGE}/{storage_id}",
            json=payload
        )

        # 200 검증
        assert response.status_code == 200, f"⛔ PATCH 실패: {response.status_code}"
        body = response.json()
        assert body.get("id") == storage_id, "⛔ PATCH 응답 ID 불일치"

        return body
    return _patch


# 오브젝트 스토리지
@pytest.fixture
def unauthorized_client():
    """토큰 없이 요청하기 위한 requests 세션"""
    return requests.Session()


@pytest.fixture(scope="function")
def object_storage_factory(api_client):
    """오브젝트 스토리지 리소스 생성 및 자동 정리 팩토리"""
    created = {"buckets": [], "users": [], "grants": []}
    endpoint = Endpoints.OBJECT_STORAGE
    
    def create_bucket(name_suffix=""):
        payload = {
            "name": f"test-bucket-{name_suffix}",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 10,
            "tags": {}
        }
        response = api_client.post(endpoint, json=payload)
        if response.status_code == 200:
            bucket_id = response.json()["id"]
            created["buckets"].append(bucket_id)
            return bucket_id
        return None
    
    def create_user(name_suffix=""):
        payload = {
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": f"test-user-{name_suffix}",
            "tags": {}
        }
        response = api_client.post(f"{endpoint}/user", json=payload)
        if response.status_code == 200:
            user_id = response.json()["id"]
            created["users"].append(user_id)
            return user_id
        return None
    
    def create_grant(bucket_id, user_id):
        payload = {
            "object_storage_id": bucket_id,
            "permission": "read_write",
            "object_storage_user_id": user_id,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        }
        response = api_client.post(f"{endpoint}/user_grant", json=payload)
        if response.status_code == 200:
            grant_id = response.json()["id"]
            created["grants"].append(grant_id)
            return grant_id
        return None
    
    # 테스트에 팩토리 제공
    factory = {
        "create_bucket": create_bucket,
        "create_user": create_user,
        "create_grant": create_grant
    }
    
    yield factory
    
    # 테스트 후 자동 정리
    # 1. 권한 삭제
    for grant_id in created["grants"]:
        try:
            api_client.delete(f"{endpoint}/user_grant/{grant_id}")
        except:
            pass
    
    # 2. 버킷 삭제
    for bucket_id in created["buckets"]:
        try:
            api_client.delete(f"{endpoint}/{bucket_id}")
        except:
            pass
    
    # 3. 사용자 삭제
    for user_id in created["users"]:
        try:
            api_client.delete(f"{endpoint}/user/{user_id}")
        except:
            pass