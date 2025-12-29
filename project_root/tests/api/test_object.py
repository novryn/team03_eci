import pytest
from src.utils.endpoints import Endpoints


def test_obj_001_dashboard_active_buckets_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"filter_status": "activated", "count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code == 200, (
        f"⛔test_obj_001_dashboard_active_buckets_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    
    assert isinstance(data, list), (
        f"⛔test_obj_001_dashboard_active_buckets_success - Response must be list, got {type(data)}"
    )
    
    if len(data) > 0:
        required_fields = ["id", "name", "status", "size_gib", "bucket_name"]
        
        for bucket in data:
            for field in required_fields:
                assert field in bucket, (
                    f"⛔test_obj_001_dashboard_active_buckets_success - Missing field: {field}"
                )
            
            assert bucket["status"] == "activated", (
                f"⛔test_obj_001_dashboard_active_buckets_success - Expected status 'activated', got '{bucket['status']}'"
            )


def test_obj_002_dashboard_active_buckets_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"filter_status": "activated", "count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_002_dashboard_active_buckets_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_003_dashboard_active_buckets_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"filter_status": "activated", "count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code in [400, 422], (
        f"⛔test_obj_003_dashboard_active_buckets_param_validation - Expected 400 or 422, got {response.status_code}"
    )


def test_obj_004_dashboard_active_users_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"filter_status": "activated", "count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code == 200, (
        f"⛔test_obj_004_dashboard_active_users_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    
    assert isinstance(data, list), (
        f"⛔test_obj_004_dashboard_active_users_success - Response must be list, got {type(data)}"
    )
    
    if len(data) > 0:
        required_fields = ["id", "name", "status"]
        
        for user in data:
            for field in required_fields:
                assert field in user, (
                    f"⛔test_obj_004_dashboard_active_users_success - Missing field: {field}"
                )
            
            assert user["status"] == "activated", (
                f"⛔test_obj_004_dashboard_active_users_success - Expected status 'activated', got '{user['status']}'"
            )


def test_obj_005_dashboard_active_users_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"filter_status": "activated", "count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_005_dashboard_active_users_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_006_dashboard_active_users_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"filter_status": "activated", "count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code in [400, 422], (
        f"⛔test_obj_006_dashboard_active_users_param_validation - Expected 400 or 422, got {response.status_code}"
    )


def test_obj_007_dashboard_user_grant_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_status": "activated", "count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code == 200, (
        f"⛔test_obj_007_dashboard_user_grant_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    
    assert isinstance(data, list), (
        f"⛔test_obj_007_dashboard_user_grant_success - Response must be list, got {type(data)}"
    )
    
    if len(data) > 0:
        required_fields = ["id", "object_storage_user_id", "object_storage_id", 
                          "permission", "status"]
        
        for grant in data:
            for field in required_fields:
                assert field in grant, (
                    f"⛔test_obj_007_dashboard_user_grant_success - Missing field: {field}"
                )
            
            assert grant["status"] == "activated", (
                f"⛔test_obj_007_dashboard_user_grant_success - Expected status 'activated', got '{grant['status']}'"
            )


def test_obj_008_dashboard_user_grant_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_status": "activated", "count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_008_dashboard_user_grant_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_009_dashboard_user_grant_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_status": "activated", "count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code in [400, 422], (
        f"⛔test_obj_009_dashboard_user_grant_param_validation - Expected 400 or 422, got {response.status_code}"
    )
    

def test_obj_010_bucket_list_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code == 200, (
        f"⛔test_obj_010_bucket_list_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    
    assert isinstance(data, list), (
        f"⛔test_obj_010_bucket_list_success - Response must be list, got {type(data)}"
    )
    
    if len(data) > 0:
        required_fields = ["id", "name", "status", "size_gib"]
        
        for bucket in data:
            for field in required_fields:
                assert field in bucket, (
                    f"⛔test_obj_010_bucket_list_success - Missing field: {field}"
                )


def test_obj_011_bucket_list_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_011_bucket_list_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_012_bucket_list_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    params = {"count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code in [400, 422], (
        f"⛔test_obj_012_bucket_list_param_validation - Expected 400 or 422, got {response.status_code}"
    )


def test_obj_013_bucket_create_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj013")
    
    assert bucket_id is not None, (
        f"⛔test_obj_013_bucket_create_success - Failed to create bucket"
    )
    
    get_response = api_client.get(f"{endpoint}/{bucket_id}")
    assert get_response.status_code == 200, (
        f"⛔test_obj_013_bucket_create_success - Created bucket not found"
    )
    
    get_data = get_response.json()

    assert get_data["id"] == bucket_id, (
        f"⛔test_obj_013_bucket_create_success - Bucket ID mismatch"
    )
    
    assert get_data["name"].startswith("test-bucket-obj013"), (
        f"⛔test_obj_013_bucket_create_success - Bucket name format mismatch"
    )


def test_obj_014_bucket_create_missing_required_field(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    payload = {
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10
    }
    
    response = api_client.post(endpoint, json=payload)
    
    assert response.status_code in [400, 422], (
        f"⛔test_obj_014_bucket_create_missing_required_field - Expected 400 or 422, got {response.status_code}"
    )


def test_obj_015_bucket_create_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    payload = {
        "name": "test-bucket",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10
    }
    
    response = unauthorized_client.post(endpoint, json=payload)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_015_bucket_create_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_016_bucket_detail_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj016")
    
    response = api_client.get(f"{endpoint}/{bucket_id}")
    
    assert response.status_code == 200, (
        f"⛔test_obj_016_bucket_detail_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    
    required_fields = ["id", "name", "status", "size_gib", "bucket_name"]
    for field in required_fields:
        assert field in data, (
            f"⛔test_obj_016_bucket_detail_success - Missing field: {field}"
        )
    
    assert data["id"] == bucket_id, (
        f"⛔test_obj_016_bucket_detail_success - Bucket ID mismatch"
    )


def test_obj_017_bucket_detail_not_found(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    fake_id = "nonexistent-bucket-id-12345"
    
    response = api_client.get(f"{endpoint}/{fake_id}")
    
    assert response.status_code == 404, (
        f"⛔test_obj_017_bucket_detail_not_found - Expected 404, got {response.status_code}"
    )


def test_obj_018_bucket_detail_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj018")
    
    response = unauthorized_client.get(f"{endpoint}/{bucket_id}")
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_018_bucket_detail_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_019_bucket_grants_with_data(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    bucket_id = object_storage_factory["create_bucket"]("obj019")
    user_id = object_storage_factory["create_user"]("obj019")
    
    user_response = api_client.get(f"{Endpoints.OBJECT_STORAGE}/user/{user_id}")
    user_data = user_response.json()
        
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    assert grant_id is not None, (
        f"⛔test_obj_019_bucket_grants_with_data - Failed to create grant"
    )
    
    params = {"filter_object_storage_id": bucket_id, "count": 50}
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code == 200, (
        f"⛔test_obj_019_bucket_grants_with_data - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert isinstance(data, list), (
        f"⛔test_obj_019_bucket_grants_with_data - Response must be list, got {type(data)}"
    )
    
    assert len(data) >= 1, (
        f"⛔test_obj_019_bucket_grants_with_data - Expected at least 1 grant, got {len(data)}"
    )
    
    grant_ids = [g.get("id") for g in data]
    assert grant_id in grant_ids, (
        f"⛔test_obj_019_bucket_grants_with_data - Created grant {grant_id} not found"
    )
    
    required_fields = ["id", "object_storage_user_id", "object_storage_id", "permission"]
    
    for grant in data:
        for field in required_fields:
            assert field in grant, (
                f"⛔test_obj_019_bucket_grants_with_data - Missing field: {field}"
            )
        
        assert grant["object_storage_id"] == bucket_id, (
            f"⛔test_obj_019_bucket_grants_with_data - Expected bucket_id {bucket_id}, got {grant['object_storage_id']}"
        )


def test_obj_020_bucket_grants_empty(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    bucket_id = object_storage_factory["create_bucket"]("obj020")
    
    params = {"filter_object_storage_id": bucket_id, "count": 50}
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code == 200, (
        f"⛔test_obj_020_bucket_grants_empty - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert isinstance(data, list), (
    f"⛔test_obj_020_bucket_grants_empty - Response must be list, got {type(data).__name__}"
    )
    assert len(data) == 0, (
        f"⛔test_obj_020_bucket_grants_empty - Expected empty array, got {len(data)} items"
    )


def test_obj_021_bucket_grants_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_object_storage_id": "some-bucket-id", "count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_021_bucket_grants_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_022_bucket_update_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj022")
    
    update_payload = {
        "name": "updated-bucket-name-obj022",
        "size_gib": 12
    }
    response = api_client.patch(f"{endpoint}/{bucket_id}", json=update_payload)
    
    assert response.status_code == 200, (
        f"⛔test_obj_022_bucket_update_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert "id" in data, (
        f"⛔test_obj_022_bucket_update_success - Missing 'id' in response"
    )
    
    get_response = api_client.get(f"{endpoint}/{bucket_id}")
    get_data = get_response.json()
    
    assert get_data["name"] == update_payload["name"], (
        f"⛔test_obj_022_bucket_update_success - Name not updated"
    )
    assert get_data["size_gib"] == update_payload["size_gib"], (
        f"⛔test_obj_022_bucket_update_success - Size not updated"
    )


def test_obj_023_bucket_update_not_found(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    fake_id = "nonexistent-bucket-id"
    payload = {"name": "updated-name"}
    
    response = api_client.patch(f"{endpoint}/{fake_id}", json=payload)
    
    assert response.status_code == 404, (
        f"⛔test_obj_023_bucket_update_not_found - Expected 404, got {response.status_code}"
    )


def test_obj_024_bucket_update_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj024")
    
    payload = {"name": "updated-name"}
    
    response = unauthorized_client.patch(f"{endpoint}/{bucket_id}", json=payload)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_024_bucket_update_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_025_bucket_delete_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj025")
    
    response = api_client.delete(f"{endpoint}/{bucket_id}")
    
    assert response.status_code == 200, (
        f"⛔test_obj_025_bucket_delete_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert data["id"] == bucket_id, (
        f"⛔test_obj_025_bucket_delete_success - Bucket ID mismatch"
    )
    assert data["status"] in ["deleting", "deleted"], (
        f"⛔test_obj_025_bucket_delete_success - Expected status 'deleting' or 'deleted', got '{data['status']}' "
    )


def test_obj_026_bucket_delete_with_grants_conflict(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj026")
    user_id = object_storage_factory["create_user"]("obj026")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    assert grant_id is not None, (
        f"⛔test_obj_026_bucket_delete_with_grants_conflict - Failed to create grant"
    )
    
    response = api_client.delete(f"{endpoint}/{bucket_id}")
    
    assert response.status_code == 409, (
        f"⛔test_obj_026_bucket_delete_with_grants_conflict - Expected 409, got {response.status_code}"
    )
    
    data = response.json()
    assert data.get("code") == "grant_found", (
        f"⛔test_obj_026_bucket_delete_with_grants_conflict - Expected 'grant_found' error code, got {data.get('code')}"
    )


def test_obj_027_bucket_delete_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}"
    
    bucket_id = object_storage_factory["create_bucket"]("obj027")
    
    response = unauthorized_client.delete(f"{endpoint}/{bucket_id}")
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_027_bucket_delete_auth_fail - Expected 401 or 403, got {response.status_code}"
    )
    

def test_obj_028_user_list_success(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"count": 50}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code == 200, (
        f"⛔test_obj_028_user_list_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    
    assert isinstance(data, list), (
        f"⛔test_obj_028_user_list_success - Response must be list, got {type(data)}"
    )
    
    if len(data) > 0:
        required_fields = ["id", "name", "status"]
        
        for user in data:
            for field in required_fields:
                assert field in user, (
                    f"⛔test_obj_028_user_list_success - Missing field: {field}"
                )


def test_obj_029_user_list_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_029_user_list_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_030_user_list_param_validation(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    params = {"count": -1}
    
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code in [400, 422], (
        f"⛔test_obj_030_user_list_param_validation - Expected 400 or 422, got {response.status_code}"
    )


def test_obj_031_user_create_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj031")
    
    assert user_id is not None, (
        f"⛔test_obj_031_user_create_success - Failed to create user"
    )
    
    get_response = api_client.get(f"{endpoint}/{user_id}")
    assert get_response.status_code == 200, (
        f"⛔test_obj_031_user_create_success - Created user not found"
    )
    
    get_data = get_response.json()
    assert "test-user-obj031" in get_data["name"], (
        f"⛔test_obj_031_user_create_success - User name mismatch"
    )


def test_obj_032_user_create_missing_required_field(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    payload = {
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    }
    
    response = api_client.post(endpoint, json=payload)
    
    assert response.status_code in [400, 422], (
        f"⛔test_obj_032_user_create_missing_required_field - Expected 400 or 422, got {response.status_code}"
    )


def test_obj_033_user_create_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    payload = {
        "name": "test-user",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    }
    
    response = unauthorized_client.post(endpoint, json=payload)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_033_user_create_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_034_user_detail_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj034")
    
    response = api_client.get(f"{endpoint}/{user_id}")
    
    assert response.status_code == 200, (
        f"⛔test_obj_034_user_detail_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    
    required_fields = ["id", "name", "status"]
    for field in required_fields:
        assert field in data, (
            f"⛔test_obj_034_user_detail_success - Missing field: {field}"
        )
    
    assert data["id"] == user_id, (
        f"⛔test_obj_034_user_detail_success - User ID mismatch"
    )


def test_obj_035_user_detail_not_found(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    fake_id = "nonexistent-user-id-12345"
    
    response = api_client.get(f"{endpoint}/{fake_id}")
    
    assert response.status_code == 404, (
        f"⛔test_obj_035_user_detail_not_found - Expected 404, got {response.status_code}"
    )


def test_obj_036_user_detail_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj036")
    
    response = unauthorized_client.get(f"{endpoint}/{user_id}")
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_036_user_detail_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_037_user_grants_with_data(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    bucket_id = object_storage_factory["create_bucket"]("obj037")
    user_id = object_storage_factory["create_user"]("obj037")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    assert grant_id is not None, (
        f"⛔test_obj_037_user_grants_with_data - Failed to create grant"
    )
    
    params = {"filter_object_storage_user_id": user_id, "count": 50}
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code == 200, (
        f"⛔test_obj_037_user_grants_with_data - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert isinstance(data, list), (
        f"⛔test_obj_037_user_grants_with_data - Response must be list, got {type(data)}"
    )
    
    assert len(data) >= 1, (
        f"⛔test_obj_037_user_grants_with_data - Expected at least 1 grant, got {len(data)}"
    )
    
    grant_ids = [g.get("id") for g in data]
    assert grant_id in grant_ids, (
        f"⛔test_obj_037_user_grants_with_data - Created grant {grant_id} not found"
    )
    
    required_fields = ["id", "object_storage_user_id", "object_storage_id", "permission"]
    
    for grant in data:
        for field in required_fields:
            assert field in grant, (
                f"⛔test_obj_037_user_grants_with_data - Missing field: {field}"
            )
        
        assert grant["object_storage_user_id"] == user_id, (
            f"⛔test_obj_037_user_grants_with_data - Expected user_id {user_id}, got {grant['object_storage_user_id']}"
        )


def test_obj_038_user_grants_empty(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    user_id = object_storage_factory["create_user"]("obj038")
    
    params = {"filter_object_storage_user_id": user_id, "count": 50}
    response = api_client.get(endpoint, params=params)
    
    assert response.status_code == 200, (
        f"⛔test_obj_038_user_grants_empty - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert isinstance(data, list), (
        f"⛔test_obj_038_user_grants_empty - Response must be list"
    )
    assert len(data) == 0, (
        f"⛔test_obj_038_user_grants_empty - Expected empty array, got {len(data)} items"
    )


def test_obj_039_user_grants_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    params = {"filter_object_storage_user_id": "some-user-id", "count": 50}
    
    response = unauthorized_client.get(endpoint, params=params)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_039_user_grants_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_040_user_update_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj040")
    
    update_payload = {
        "name": "updated-user-name-obj040"
    }
    response = api_client.patch(f"{endpoint}/{user_id}", json=update_payload)
    
    assert response.status_code == 200, (
        f"⛔test_obj_040_user_update_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert "id" in data, (
        f"⛔test_obj_040_user_update_success - Missing 'id' in response"
    )
    
    get_response = api_client.get(f"{endpoint}/{user_id}")
    get_data = get_response.json()
    
    assert get_data["name"] == update_payload["name"], (
        f"⛔test_obj_040_user_update_success - Name not updated"
    )


def test_obj_041_user_update_not_found(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    fake_id = "nonexistent-user-id"
    payload = {"name": "updated-name"}
    
    response = api_client.patch(f"{endpoint}/{fake_id}", json=payload)
    
    assert response.status_code == 404, (
        f"⛔test_obj_041_user_update_not_found - Expected 404, got {response.status_code}"
    )


def test_obj_042_user_update_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj042")
    
    payload = {"name": "updated-name"}
    
    response = unauthorized_client.patch(f"{endpoint}/{user_id}", json=payload)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_042_user_update_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_043_user_delete_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj043")
    
    response = api_client.delete(f"{endpoint}/{user_id}")
    
    assert response.status_code == 200, (
        f"⛔test_obj_043_user_delete_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert data["id"] == user_id, (
        f"⛔test_obj_043_user_delete_success - User ID mismatch"
    )
    assert data["status"] in ["deleting", "deleted"], (
        f"⛔test_obj_025_bucket_delete_success - Expected status 'deleting' or 'deleted', got '{data['status']}' "
    )


def test_obj_044_user_delete_with_grants_conflict(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    bucket_id = object_storage_factory["create_bucket"]("obj044")
    user_id = object_storage_factory["create_user"]("obj044")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    assert grant_id is not None, (
        f"⛔test_obj_044_user_delete_with_grants_conflict - Failed to create grant"
    )
    
    response = api_client.delete(f"{endpoint}/{user_id}")
    
    assert response.status_code == 409, (
        f"⛔test_obj_044_user_delete_with_grants_conflict - Expected 409, got {response.status_code}"
    )
    
    data = response.json()
    assert data.get("code") == "grant_found", (
        f"⛔test_obj_044_user_delete_with_grants_conflict - Expected 'grant_found' error code, got {data.get('code')}"
    )


def test_obj_045_user_delete_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user"
    
    user_id = object_storage_factory["create_user"]("obj045")
    
    response = unauthorized_client.delete(f"{endpoint}/{user_id}")
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_045_user_delete_auth_fail - Expected 401 or 403, got {response.status_code}"
    )
    

def test_obj_046_grant_create_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    bucket_id = object_storage_factory["create_bucket"]("obj046")
    user_id = object_storage_factory["create_user"]("obj046")
    
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    assert grant_id is not None, (
        f"⛔test_obj_046_grant_create_success - Failed to create grant"
    )
    
    params = {"filter_object_storage_id": bucket_id, "count": 50}
    get_response = api_client.get(endpoint, params=params)
    
    assert get_response.status_code == 200, (
        f"⛔test_obj_046_grant_create_success - Grant list query failed"
    )
    
    grants = get_response.json()
    grant_ids = [g.get("id") for g in grants]
    
    assert grant_id in grant_ids, (
        f"⛔test_obj_046_grant_create_success - Created grant not found in list"
    )


def test_obj_047_grant_create_missing_required_field(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    payload = {
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "permission": "read_write"
    }
    
    response = api_client.post(endpoint, json=payload)
    
    assert response.status_code in [400, 422], (
        f"⛔test_obj_047_grant_create_missing_required_field - Expected 400 or 422, got {response.status_code}"
    )


def test_obj_048_grant_create_auth_fail(unauthorized_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    payload = {
        "object_storage_id": "some-bucket-id",
        "permission": "read_write",
        "object_storage_user_id": "some-user-id",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    }
    
    response = unauthorized_client.post(endpoint, json=payload)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_048_grant_create_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_049_grant_update_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    bucket_id = object_storage_factory["create_bucket"]("obj049")
    user_id = object_storage_factory["create_user"]("obj049")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    assert grant_id is not None, (
        f"⛔test_obj_049_grant_update_success - Failed to create grant"
    )

    params = {"filter_object_storage_id": bucket_id, "count": 50}
    check_response = api_client.get(endpoint, params=params)
    current_grant = next((g for g in check_response.json() if g.get("id") == grant_id), None)
    print(f"\n[DEBUG] Current permission: {current_grant.get('permission')}")
    
    update_payload = {
        "permission": "read_only"
    }
    response = api_client.patch(f"{endpoint}/{grant_id}", json=update_payload)
    
    print(f"[DEBUG] Status: {response.status_code}")
    print(f"[DEBUG] Response: {response.text}")

    assert response.status_code == 200, (
        f"⛔test_obj_049_grant_update_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert "id" in data, (
        f"⛔test_obj_049_grant_update_success - Missing 'id' in response"
    )
    
    params = {"filter_object_storage_id": bucket_id, "count": 50}
    get_response = api_client.get(endpoint, params=params)
    get_data = get_response.json()
    
    updated_grant = next((g for g in get_data if g.get("id") == grant_id), None)
    assert updated_grant is not None, (
        f"⛔test_obj_049_grant_update_success - Updated grant not found"
    )
    assert updated_grant["permission"] == "read_only", (
        f"⛔test_obj_049_grant_update_success - Permission not updated"
    )


def test_obj_050_grant_update_not_found(api_client):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    fake_id = "nonexistent-grant-id"
    payload = {"permission": "read_only"}
    
    response = api_client.patch(f"{endpoint}/{fake_id}", json=payload)
    
    assert response.status_code == 404, (
        f"⛔test_obj_050_grant_update_not_found - Expected 404, got {response.status_code}"
    )


def test_obj_051_grant_update_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    bucket_id = object_storage_factory["create_bucket"]("obj051")
    user_id = object_storage_factory["create_user"]("obj051")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    assert grant_id is not None, (
        f"⛔test_obj_051_grant_update_auth_fail - Failed to create grant"
    )
    
    payload = {"permission": "read_only"}
    
    response = unauthorized_client.patch(f"{endpoint}/{grant_id}", json=payload)
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_051_grant_update_auth_fail - Expected 401 or 403, got {response.status_code}"
    )


def test_obj_052_grant_delete_success(api_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    bucket_id = object_storage_factory["create_bucket"]("obj052")
    user_id = object_storage_factory["create_user"]("obj052")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    assert grant_id is not None, (
        f"⛔test_obj_052_grant_delete_success - Failed to create grant"
    )
    
    response = api_client.delete(f"{endpoint}/{grant_id}")
    
    assert response.status_code == 200, (
        f"⛔test_obj_052_grant_delete_success - Expected 200, got {response.status_code}"
    )
    
    data = response.json()
    assert data["id"] == grant_id, (
        f"⛔test_obj_052_grant_delete_success - Grant ID mismatch"
    )
    
    params = {"filter_object_storage_id": bucket_id, "count": 50}
    get_response = api_client.get(endpoint, params=params)
    get_data = get_response.json()
    
    deleted_grant = next((g for g in get_data if g.get("id") == grant_id), None)
    
    if deleted_grant is not None:
        assert deleted_grant["status"] in ["deleting", "deleted"], (
            f"⛔test_obj_052_grant_delete_success - Expected status 'deleting' or 'deleted', got '{deleted_grant['status']}'"
        )
    

def test_obj_054_grant_delete_auth_fail(api_client, unauthorized_client, object_storage_factory):
    endpoint = f"{Endpoints.OBJECT_STORAGE}/user_grant"
    
    bucket_id = object_storage_factory["create_bucket"]("obj054")
    user_id = object_storage_factory["create_user"]("obj054")
    grant_id = object_storage_factory["create_grant"](bucket_id, user_id)
    
    assert grant_id is not None, (
        f"⛔test_obj_054_grant_delete_auth_fail - Failed to create grant"
    )
    
    response = unauthorized_client.delete(f"{endpoint}/{grant_id}")
    
    assert response.status_code in [401, 403], (
        f"⛔test_obj_054_grant_delete_auth_fail - Expected 401 or 403, got {response.status_code}"
    )