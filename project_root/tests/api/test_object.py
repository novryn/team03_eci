import pytest
import requests
from src.utils.endpoints import Endpoints


# OBJ_001: 대시보드 - 활성 버킷 조회 - 정상
def test_obj_001_dashboard_active_buckets_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"filter_status": "activated", "count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response Body 파싱
    data = response.json()
    
    # 3. 배열 형태 검증
    assert isinstance(data, list), f"Response must be list, got {type(data)}"
    
    # 4. 데이터가 있는 경우 필수 필드 및 status 검증
    if len(data) > 0:
        required_fields = ["id", "name", "status", "size_gib", "bucket_name"]
        
        for bucket in data:
            for field in required_fields:
                assert field in bucket, f"Missing field: {field}"
            
            assert bucket["status"] == "activated", \
                f"Expected status 'activated', got '{bucket['status']}'"


# OBJ_002: 대시보드 - 활성 버킷 조회 - 인증 실패
def test_obj_002_dashboard_active_buckets_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"filter_status": "activated", "count": 50}
    
    # 토큰 없이 요청
    response = unauthorized_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_003: 대시보드 - 활성 버킷 조회 - 파라미터 검증
def test_obj_003_dashboard_active_buckets_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"filter_status": "activated", "count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (400 또는 422)
    assert response.status_code in [400, 422], \
        f"Expected 400 or 422, got {response.status_code}"


# OBJ_004: 대시보드 - 활성 사용자 조회 - 정상
def test_obj_004_dashboard_active_users_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"filter_status": "activated", "count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response Body 파싱
    data = response.json()
    
    # 3. 배열 형태 검증
    assert isinstance(data, list), f"Response must be list, got {type(data)}"
    
    # 4. 데이터가 있는 경우 필수 필드 및 status 검증
    if len(data) > 0:
        required_fields = ["id", "name", "status"]
        
        for user in data:
            for field in required_fields:
                assert field in user, f"Missing field: {field}"
            
            assert user["status"] == "activated", \
                f"Expected status 'activated', got '{user['status']}'"


# OBJ_005: 대시보드 - 활성 사용자 조회 - 인증 실패
def test_obj_005_dashboard_active_users_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"filter_status": "activated", "count": 50}
    
    # 토큰 없이 요청
    response = unauthorized_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_006: 대시보드 - 활성 사용자 조회 - 파라미터 검증
def test_obj_006_dashboard_active_users_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"filter_status": "activated", "count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (400 또는 422)
    assert response.status_code in [400, 422], \
        f"Expected 400 or 422, got {response.status_code}"


# OBJ_007: 대시보드 - 권한/연결 조회 - 정상
def test_obj_007_dashboard_user_grant_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_status": "activated", "count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response Body 파싱
    data = response.json()
    
    # 3. 배열 형태 검증
    assert isinstance(data, list), f"Response must be list, got {type(data)}"
    
    # 4. 데이터가 있는 경우 필수 필드 및 status 검증
    if len(data) > 0:
        required_fields = ["id", "object_storage_user_id", "object_storage_id", 
                          "permission", "status"]
        
        for grant in data:
            for field in required_fields:
                assert field in grant, f"Missing field: {field}"
            
            assert grant["status"] == "activated", \
                f"Expected status 'activated', got '{grant['status']}'"


# OBJ_008: 대시보드 - 권한/연결 조회 - 인증 실패
def test_obj_008_dashboard_user_grant_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_status": "activated", "count": 50}
    
    # 토큰 없이 요청
    response = unauthorized_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_009: 대시보드 - 권한/연결 조회 - 파라미터 검증
def test_obj_009_dashboard_user_grant_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_status": "activated", "count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (400 또는 422)
    assert response.status_code in [400, 422], \
        f"Expected 400 or 422, got {response.status_code}"
    

# OBJ_010: 버킷 목록 조회 - 정상
def test_obj_010_bucket_list_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response Body 파싱
    data = response.json()
    
    # 3. 배열 형태 검증
    assert isinstance(data, list), f"Response must be list, got {type(data)}"
    
    # 4. 데이터가 있는 경우 필수 필드 검증
    if len(data) > 0:
        required_fields = ["id", "name", "status", "size_gib"]
        
        for bucket in data:
            for field in required_fields:
                assert field in bucket, f"Missing field: {field}"


# OBJ_011: 버킷 목록 조회 - 인증 실패
def test_obj_011_bucket_list_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_012: 버킷 목록 조회 - 파라미터 검증
def test_obj_012_bucket_list_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (400 또는 422)
    assert response.status_code in [400, 422], \
        f"Expected 400 or 422, got {response.status_code}"


# OBJ_013: 버킷 생성 - 정상
def test_obj_013_bucket_create_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj013")
    
    # 1. 생성 성공 확인
    assert bucket_id is not None, "Failed to create bucket"
    
    # 2. 생성된 버킷 조회로 검증
    get_response = api_client.get(f"{endpoint}/{bucket_id}")
    assert get_response.status_code == 200, "Created bucket not found"
    
    get_data = get_response.json()
    assert get_data["name"] == "test-bucket-obj013", "Bucket name mismatch"


# OBJ_014: 버킷 생성 - 필수값 누락
def test_obj_014_bucket_create_missing_required_field(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    payload = {
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10
    }
    
    response = api_client.post(endpoint, json=payload)
    
    # 1. Status Code 검증 (400 또는 422)
    assert response.status_code in [400, 422], \
        f"Expected 400 or 422, got {response.status_code}"


# OBJ_015: 버킷 생성 - 인증 실패
def test_obj_015_bucket_create_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    payload = {
        "name": "test-bucket",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10
    }
    
    response = unauthorized_client.post(endpoint, json=payload)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_016: 버킷 상세 조회 - 정상
def test_obj_016_bucket_detail_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj016")
    
    # 테스트: 버킷 상세 조회
    response = api_client.get(f"{endpoint}/{bucket_id}")
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response Body 파싱
    data = response.json()
    
    # 3. 필수 필드 검증
    required_fields = ["id", "name", "status", "size_gib", "bucket_name"]
    for field in required_fields:
        assert field in data, f"Missing field: {field}"
    
    # 4. bucket_id 일치 확인
    assert data["id"] == bucket_id, "Bucket ID mismatch"


# OBJ_017: 버킷 상세 조회 - 존재하지 않는 ID
def test_obj_017_bucket_detail_not_found(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    fake_id = "nonexistent-bucket-id-12345"
    
    response = api_client.get(f"{endpoint}/{fake_id}")
    
    # 1. Status Code 검증 (404)
    assert response.status_code == 404, f"Expected 404, got {response.status_code}"


# OBJ_018: 버킷 상세 조회 - 인증 실패
def test_obj_018_bucket_detail_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    # 실제 존재하는 버킷 생성
    bucket_id = object_storage_factory["create_bucket"]("obj018")
    
    # 토큰 없이 조회
    response = unauthorized_client.get(f"{endpoint}/{bucket_id}")
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_019: 버킷별 권한 조회 - 정상 (권한 있음)
def test_obj_019_bucket_grants_with_data(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    bucket_id = object_storage_factory["create_bucket"]("obj019")
    user_id = object_storage_factory["create_user"]("obj019")
    
    # 사용자 상태 직접 확인
    user_response = api_client.get(f"{Endpoints.OBJECT_STORAGE}/user/{user_id}")
    user_data = user_response.json()
    print(f"\n[CHECK] User status: {user_data.get('status')}")
    
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    # grant_id 생성 확인
    assert grant_id is not None, "Failed to create grant"
    
    # 권한 조회
    params = {"filter_object_storage_id": bucket_id, "count": 50}
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. 배열 형태 검증
    data = response.json()
    assert isinstance(data, list), f"Response must be list, got {type(data)}"
    
    # 3. 최소 1개 있어야 함 (방금 만든 권한)
    assert len(data) >= 1, f"Expected at least 1 grant, got {len(data)}"
    
    # 4. 방금 생성한 grant_id가 목록에 있는지 확인
    grant_ids = [g.get("id") for g in data]
    assert grant_id in grant_ids, f"Created grant {grant_id} not found"
    
    # 5. 필수 필드 검증
    required_fields = ["id", "object_storage_user_id", "object_storage_id", "permission"]
    
    for grant in data:
        for field in required_fields:
            assert field in grant, f"Missing field: {field}"
        
        assert grant["object_storage_id"] == bucket_id, \
            f"Expected bucket_id {bucket_id}, got {grant['object_storage_id']}"


# OBJ_020: 버킷별 권한 조회 - 정상 (권한 없음)
def test_obj_020_bucket_grants_empty(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    # 권한이 없는 버킷만 생성
    bucket_id = object_storage_factory["create_bucket"]("obj020")
    
    # 권한 조회
    params = {"filter_object_storage_id": bucket_id, "count": 50}
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. 빈 배열 검증
    data = response.json()
    assert isinstance(data, list), f"Response must be list"
    assert len(data) == 0, f"Expected empty array, got {len(data)} items"


# OBJ_021: 버킷별 권한 조회 - 인증 실패
def test_obj_021_bucket_grants_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_object_storage_id": "some-bucket-id", "count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_022: 버킷 수정 - 정상
def test_obj_022_bucket_update_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj022")
    
    # 테스트: 버킷 수정
    update_payload = {
        "name": "updated-bucket-name-obj022",
        "size_gib": 12
    }
    response = api_client.patch(f"{endpoint}/{bucket_id}", json=update_payload)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response에 bucket_id 포함 확인
    data = response.json()
    assert "id" in data, "Missing 'id' in response"
    
    # 3. 후속 조회로 수정 확인
    get_response = api_client.get(f"{endpoint}/{bucket_id}")
    get_data = get_response.json()
    
    assert get_data["name"] == update_payload["name"], "Name not updated"
    assert get_data["size_gib"] == update_payload["size_gib"], "Size not updated"


# OBJ_023: 버킷 수정 - 존재하지 않는 ID
def test_obj_023_bucket_update_not_found(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    fake_id = "nonexistent-bucket-id"
    payload = {"name": "updated-name"}
    
    response = api_client.patch(f"{endpoint}/{fake_id}", json=payload)
    
    # 1. Status Code 검증 (404)
    assert response.status_code == 404, f"Expected 404, got {response.status_code}"


# OBJ_024: 버킷 수정 - 인증 실패
def test_obj_024_bucket_update_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    # 실제 존재하는 버킷 생성
    bucket_id = object_storage_factory["create_bucket"]("obj024")
    
    payload = {"name": "updated-name"}
    
    # 토큰 없이 수정 시도
    response = unauthorized_client.patch(f"{endpoint}/{bucket_id}", json=payload)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_025: 버킷 삭제 - 정상
def test_obj_025_bucket_delete_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj025")
    
    # 테스트: 버킷 삭제
    response = api_client.delete(f"{endpoint}/{bucket_id}")
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response Body 검증
    data = response.json()
    assert data["id"] == bucket_id, "Bucket ID mismatch"
    assert data["status"] in ["deleting", "deleted"], \
        f"Expected status 'deleting' or 'deleted', got '{data['status']}'"


# OBJ_026: 버킷 삭제 - 권한 존재 시 실패 (비즈니스 로직)
def test_obj_026_bucket_delete_with_grants_conflict(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    # 사전 준비: 버킷 + 사용자 + 권한 생성
    bucket_id = object_storage_factory["create_bucket"]("obj026")
    user_id = object_storage_factory["create_user"]("obj026")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    # grant 생성 확인
    assert grant_id is not None, "Failed to create grant"
    
    # 테스트: 권한이 있는 버킷 삭제 시도
    response = api_client.delete(f"{endpoint}/{bucket_id}")
    
    # 1. Status Code 검증 (409)
    assert response.status_code == 409, f"Expected 409, got {response.status_code}"
    
    # 2. Response Body 검증
    data = response.json()
    assert data.get("code") == "grant_found", \
        f"Expected 'grant_found' error code, got {data.get('code')}"


# OBJ_027: 버킷 삭제 - 인증 실패
def test_obj_027_bucket_delete_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    # 실제 존재하는 버킷 생성
    bucket_id = object_storage_factory["create_bucket"]("obj027")
    
    # 토큰 없이 삭제 시도
    response = unauthorized_client.delete(f"{endpoint}/{bucket_id}")
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"
    

# OBJ_028: 사용자 목록 조회 - 정상
def test_obj_028_user_list_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response Body 파싱
    data = response.json()
    
    # 3. 배열 형태 검증
    assert isinstance(data, list), f"Response must be list, got {type(data)}"
    
    # 4. 데이터가 있는 경우 필수 필드 검증
    if len(data) > 0:
        required_fields = ["id", "name", "status"]
        
        for user in data:
            for field in required_fields:
                assert field in user, f"Missing field: {field}"


# OBJ_029: 사용자 목록 조회 - 인증 실패
def test_obj_029_user_list_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_030: 사용자 목록 조회 - 파라미터 검증
def test_obj_030_user_list_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (400 또는 422)
    assert response.status_code in [400, 422], \
        f"Expected 400 or 422, got {response.status_code}"


# OBJ_031: 사용자 생성 - 정상
def test_obj_031_user_create_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj031")
    
    # 1. 생성 성공 확인
    assert user_id is not None, "Failed to create user"
    
    # 2. 생성된 사용자 조회로 검증
    get_response = api_client.get(f"{endpoint}/{user_id}")
    assert get_response.status_code == 200, "Created user not found"
    
    get_data = get_response.json()
    assert "test-user-obj031" in get_data["name"], "User name mismatch"


# OBJ_032: 사용자 생성 - 필수값 누락
def test_obj_032_user_create_missing_required_field(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    payload = {
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        # name 누락
    }
    
    response = api_client.post(endpoint, json=payload)
    
    # 1. Status Code 검증 (400 또는 422)
    assert response.status_code in [400, 422], \
        f"Expected 400 or 422, got {response.status_code}"


# OBJ_033: 사용자 생성 - 인증 실패
def test_obj_033_user_create_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    payload = {
        "name": "test-user",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    }
    
    response = unauthorized_client.post(endpoint, json=payload)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_034: 사용자 상세 조회 - 정상
def test_obj_034_user_detail_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj034")
    
    # 테스트: 사용자 상세 조회
    response = api_client.get(f"{endpoint}/{user_id}")
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response Body 파싱
    data = response.json()
    
    # 3. 필수 필드 검증
    required_fields = ["id", "name", "status"]
    for field in required_fields:
        assert field in data, f"Missing field: {field}"
    
    # 4. user_id 일치 확인
    assert data["id"] == user_id, "User ID mismatch"


# OBJ_035: 사용자 상세 조회 - 존재하지 않는 ID
def test_obj_035_user_detail_not_found(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    fake_id = "nonexistent-user-id-12345"
    
    response = api_client.get(f"{endpoint}/{fake_id}")
    
    # 1. Status Code 검증 (404)
    assert response.status_code == 404, f"Expected 404, got {response.status_code}"


# OBJ_036: 사용자 상세 조회 - 인증 실패
def test_obj_036_user_detail_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    # 실제 존재하는 사용자 생성
    user_id = object_storage_factory["create_user"]("obj036")
    
    # 토큰 없이 조회
    response = unauthorized_client.get(f"{endpoint}/{user_id}")
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_037: 사용자별 권한 조회 - 정상 (권한 있음)
def test_obj_037_user_grants_with_data(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    # 사전 준비: 버킷 + 사용자 + 권한 생성
    bucket_id = object_storage_factory["create_bucket"]("obj037")
    user_id = object_storage_factory["create_user"]("obj037")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    # grant_id 생성 확인
    assert grant_id is not None, "Failed to create grant"
    
    # 사용자별 권한 조회
    params = {"filter_object_storage_user_id": user_id, "count": 50}
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. 배열 형태 검증
    data = response.json()
    assert isinstance(data, list), f"Response must be list, got {type(data)}"
    
    # 3. 최소 1개 있어야 함 (방금 만든 권한)
    assert len(data) >= 1, f"Expected at least 1 grant, got {len(data)}"
    
    # 4. 방금 생성한 grant_id가 목록에 있는지 확인
    grant_ids = [g.get("id") for g in data]
    assert grant_id in grant_ids, f"Created grant {grant_id} not found"
    
    # 5. 필수 필드 검증
    required_fields = ["id", "object_storage_user_id", "object_storage_id", "permission"]
    
    for grant in data:
        for field in required_fields:
            assert field in grant, f"Missing field: {field}"
        
        assert grant["object_storage_user_id"] == user_id, \
            f"Expected user_id {user_id}, got {grant['object_storage_user_id']}"


# OBJ_038: 사용자별 권한 조회 - 정상 (권한 없음)
def test_obj_038_user_grants_empty(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    # 권한이 없는 사용자만 생성
    user_id = object_storage_factory["create_user"]("obj038")
    
    # 사용자별 권한 조회
    params = {"filter_object_storage_user_id": user_id, "count": 50}
    response = api_client.get(endpoint, params=params)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. 빈 배열 검증
    data = response.json()
    assert isinstance(data, list), f"Response must be list"
    assert len(data) == 0, f"Expected empty array, got {len(data)} items"


# OBJ_039: 사용자별 권한 조회 - 인증 실패
def test_obj_039_user_grants_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_object_storage_user_id": "some-user-id", "count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_040: 사용자 수정 - 정상
def test_obj_040_user_update_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj040")
    
    # 테스트: 사용자 수정
    update_payload = {
        "name": "updated-user-name-obj040"
    }
    response = api_client.patch(f"{endpoint}/{user_id}", json=update_payload)
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response에 user_id 포함 확인
    data = response.json()
    assert "id" in data, "Missing 'id' in response"
    
    # 3. 후속 조회로 수정 확인
    get_response = api_client.get(f"{endpoint}/{user_id}")
    get_data = get_response.json()
    
    assert get_data["name"] == update_payload["name"], "Name not updated"


# OBJ_041: 사용자 수정 - 존재하지 않는 ID
def test_obj_041_user_update_not_found(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    fake_id = "nonexistent-user-id"
    payload = {"name": "updated-name"}
    
    response = api_client.patch(f"{endpoint}/{fake_id}", json=payload)
    
    # 1. Status Code 검증 (404)
    assert response.status_code == 404, f"Expected 404, got {response.status_code}"


# OBJ_042: 사용자 수정 - 인증 실패
def test_obj_042_user_update_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    # 실제 존재하는 사용자 생성
    user_id = object_storage_factory["create_user"]("obj042")
    
    payload = {"name": "updated-name"}
    
    # 토큰 없이 수정 시도
    response = unauthorized_client.patch(f"{endpoint}/{user_id}", json=payload)
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"


# OBJ_043: 사용자 삭제 - 정상
def test_obj_043_user_delete_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj043")
    
    # 테스트: 사용자 삭제
    response = api_client.delete(f"{endpoint}/{user_id}")
    
    # 1. Status Code 검증
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # 2. Response Body 검증
    data = response.json()
    assert data["id"] == user_id, "User ID mismatch"
    assert data["status"] in ["deleting", "deleted"], \
        f"Expected status 'deleting' or 'deleted', got '{data['status']}'"


# OBJ_044: 사용자 삭제 - 권한 존재 시 실패 (비즈니스 로직)
def test_obj_044_user_delete_with_grants_conflict(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    # 사전 준비: 버킷 + 사용자 + 권한 생성
    bucket_id = object_storage_factory["create_bucket"]("obj044")
    user_id = object_storage_factory["create_user"]("obj044")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    # grant 생성 확인
    assert grant_id is not None, "Failed to create grant"
    
    # 테스트: 권한이 있는 사용자 삭제 시도
    response = api_client.delete(f"{endpoint}/{user_id}")
    
    # 1. Status Code 검증 (409)
    assert response.status_code == 409, f"Expected 409, got {response.status_code}"
    
    # 2. Response Body 검증
    data = response.json()
    assert data.get("code") == "grant_found", \
        f"Expected 'grant_found' error code, got {data.get('code')}"


# OBJ_045: 사용자 삭제 - 인증 실패
def test_obj_045_user_delete_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    # 실제 존재하는 사용자 생성
    user_id = object_storage_factory["create_user"]("obj045")
    
    # 토큰 없이 삭제 시도
    response = unauthorized_client.delete(f"{endpoint}/{user_id}")
    
    # 1. Status Code 검증 (401 또는 403)
    assert response.status_code in [401, 403], \
        f"Expected 401 or 403, got {response.status_code}"