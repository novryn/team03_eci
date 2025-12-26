import pytest
import time
from src.utils.endpoints import Endpoints
from dotenv import load_dotenv
from tests.auth.token_manager import TokenManager
from src.utils.api_client import APIClient
import requests

load_dotenv()

@pytest.fixture(scope="session")
def access_token():
    manager = TokenManager()
    return manager.get_token()

@pytest.fixture(scope="session")
def api_client(access_token):
    return APIClient(access_token)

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