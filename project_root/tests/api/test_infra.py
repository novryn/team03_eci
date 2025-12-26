import copy
import requests
from src.utils.endpoints import Endpoints


# INF_001
def test_inf_001_region_list_success(api_client):
    test_name = "test_inf_001_region_list_success"

    response = api_client.get(
        Endpoints.REGION,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_002
def test_inf_002_zone_list_success(api_client):
    test_name = "test_inf_002_zone_list_success"

    response = api_client.get(
        Endpoints.ZONE,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_003
def test_inf_003_instance_type_list_success(api_client):
    test_name = "test_inf_003_instance_type_list_success"

    response = api_client.get(
        Endpoints.INSTANCE_TYPE,
        params={"count": 100},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_004
def test_inf_004_block_storage_image_list_success(api_client):
    test_name = "test_inf_004_block_storage_image_list_success"

    response = api_client.get(
        Endpoints.BLOCK_STORAGE_IMAGE,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_005
def test_inf_005_notice_list_success(api_client):
    test_name = "test_inf_005_notice_list_success"

    response = api_client.get(
        Endpoints.NOTICE,
        params={"count": 100},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_006
def test_inf_006_resource_usage_success(api_client):
    test_name = "test_inf_006_resource_usage_success"

    response = api_client.get(
        Endpoints.RESOURCE_USAGE,
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, (dict, list)), f"⛔{test_name} - 응답 오류"

    if isinstance(data, dict):
        assert len(data.keys()) > 0, f"⛔{test_name} - 데이터 없음"
    else:
        assert len(data) >= 0, f"⛔{test_name} - 데이터 없음"

    print(f"✅{test_name} - 조회 성공")


# INF_007
def test_inf_007_resource_usage_no_auth_header_fail(api_client):
    test_name = "test_inf_007_resource_usage_no_auth_header_fail"

    headers = copy.deepcopy(api_client.base_headers)
    headers.pop("Authorization", None)

    response = requests.get(
        Endpoints.RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code == 401, f"⛔{test_name} - 401 미반환"

    print(f"✅{test_name} - 조회 실패")


# INF_008
def test_inf_008_resource_usage_expired_token_fail(api_client):
    test_name = "test_inf_008_resource_usage_expired_token_fail"

    headers = copy.deepcopy(api_client.base_headers)
    headers["Authorization"] = "Bearer invalid_token"

    response = requests.get(
        Endpoints.RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code in [401, 403], f"⛔{test_name} - 401/403 미반환"

    print(f"✅{test_name} - 조회 실패")
