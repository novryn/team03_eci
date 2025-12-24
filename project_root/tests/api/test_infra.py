import copy
import requests
from src.utils.endpoints import Endpoints


# Endpoint 정의 (INF)
REGION = f"{Endpoints.BASE_URL}/user/region"
ZONE = f"{Endpoints.BASE_URL}/user/infra/zone"
INSTANCE_TYPE = f"{Endpoints.BASE_URL}/user/infra/instance_type"
BLOCK_STORAGE_IMAGE = f"{Endpoints.BASE_URL}/user/infra/block_storage_image"
NOTICE = f"{Endpoints.BASE_URL}/user/notice"
RESOURCE_USAGE = f"{Endpoints.BASE_URL}/user/organization/resource_usage"


# INF_001
def test_inf001_region_list_success(api_client):
    test_name = "test_inf001_region_list_success"

    response = api_client.get(
        REGION,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_002
def test_inf002_zone_list_success(api_client):
    test_name = "test_inf002_zone_list_success"

    response = api_client.get(
        ZONE,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_003
def test_inf003_instance_type_list_success(api_client):
    test_name = "test_inf003_instance_type_list_success"

    response = api_client.get(
        INSTANCE_TYPE,
        params={"count": 100},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_004
def test_inf004_block_storage_image_list_success(api_client):
    test_name = "test_inf004_block_storage_image_list_success"

    response = api_client.get(
        BLOCK_STORAGE_IMAGE,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_005
def test_inf005_notice_list_success(api_client):
    test_name = "test_inf005_notice_list_success"

    response = api_client.get(
        NOTICE,
        params={"count": 100},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")


# INF_006
def test_inf006_resource_usage_success(api_client):
    test_name = "test_inf006_resource_usage_success"

    response = api_client.get(
        RESOURCE_USAGE,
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
def test_inf007_resource_usage_no_auth_header_401(api_client):
    test_name = "test_inf007_resource_usage_no_auth_header_401"

    headers = copy.deepcopy(api_client.base_headers)
    headers.pop("Authorization", None)

    response = requests.get(
        RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code == 401, f"⛔{test_name} - 401 미반환"

    print(f"✅{test_name} - 조회 실패")


# INF_008
def test_inf008_resource_usage_expired_token_401(api_client):
    test_name = "test_inf008_resource_usage_expired_token_401"

    headers = copy.deepcopy(api_client.base_headers)
    headers["Authorization"] = "Bearer invalid_token"

    response = requests.get(
        RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code in [401, 403], f"⛔{test_name} - 401/403 미반환"

    print(f"✅{test_name} - 조회 실패")
