import pytest
import time
import os
from src.utils.endpoints import Endpoints
from dotenv import load_dotenv
from src.utils.api_client import APIClient
import requests
from src.utils.exceptions import TokenNotProvidedError

load_dotenv()

@pytest.fixture(scope="session")
def api_client():
    token = os.getenv("ECI_ACCESS_TOKEN")
    if not token:
       raise TokenNotProvidedError("ECI_ACCESS_TOKEN 없음")

    return APIClient(token)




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
        import random
        unique_id = f"{int(time.time())}-{random.randint(1000, 9999)}"
        bucket_name = f"test-bucket-{name_suffix}-{unique_id}"
        
        payload = {
            "name": bucket_name,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 10,
            "tags": {}
        }
        
        print(f"[DEBUG] Creating bucket: {bucket_name}")
        response = api_client.post(endpoint, json=payload)
        print(f"[DEBUG] Create bucket response: {response.status_code}")
        
        if response.status_code != 200:
            print(f"[ERROR] Bucket creation failed: {response.text[:200]}")
            return None
        
        bucket_id = response.json()["id"]
        created["buckets"].append(bucket_id)
        return bucket_id
    
    def create_user(name_suffix=""):
        import random
        unique_id = f"{int(time.time())}-{random.randint(1000, 9999)}"
        user_name = f"test-user-{name_suffix}-{unique_id}"
        
        payload = {
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": user_name,
            "tags": {}
        }
        
        print(f"[DEBUG] Creating user: {user_name}")
        response = api_client.post(f"{endpoint}/user", json=payload)
        print(f"[DEBUG] Create user response: {response.status_code}")
        
        if response.status_code != 200:
            print(f"[ERROR] User creation failed: {response.text}")
            return None
        
        user_id = response.json()["id"]
        created["users"].append(user_id)
        
        # 사용자 활성화 대기 (최대 30초)
        print(f"[DEBUG] Waiting for user {user_id} to be activated...")
        for i in range(30):
            check_response = api_client.get(f"{endpoint}/user/{user_id}")
            if check_response.status_code == 200:
                user_data = check_response.json()
                status = user_data.get("status")
                print(f"[DEBUG] User status: {status} (attempt {i+1})")
                
                if status == "activated":
                    print(f"[DEBUG] User activated!")
                    return user_id
            
            time.sleep(1)
        
        print(f"[WARNING] User not activated after 30 seconds, status: {user_data.get('status')}")
        return user_id
    
    def create_grant(bucket_id, user_id):
        if not bucket_id or not user_id:
            print(f"[ERROR] bucket_id or user_id is None!")
            return None
        
        payload = {
            "object_storage_id": bucket_id,
            "permission": "read_write",
            "object_storage_user_id": user_id,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        }
        
        response = api_client.post(f"{endpoint}/user_grant", json=payload)
        
        # 200 또는 201 모두 성공으로 처리
        if response.status_code in [200, 201]:
            grant_id = response.json().get("id")
            if grant_id:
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
    
    # 테스트 후 자동 정리 (역순으로!)
    # 1. 권한 먼저 삭제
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
