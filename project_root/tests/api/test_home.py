import copy
import requests
from src.utils.endpoints import Endpoints

# Endpoint 정의
RESOURCE_USAGE = f"{Endpoints.BASE_URL}/user/organization/resource_usage"
VIRTUAL_MACHINE = f"{Endpoints.BASE_URL}/user/resource/compute/virtual_machine"
VM_ALLOCATION = f"{Endpoints.BASE_URL}/user/resource/compute/virtual_machine_allocation"
BLOCK_STORAGE = f"{Endpoints.BASE_URL}/user/resource/storage/block_storage"
NOTICE = f"{Endpoints.BASE_URL}/user/notice"

# HM_001
def test_hm001_resource_usage_success(api_client):
    test_name = "test_hm001_resource_usage_success"

    response = api_client.get(RESOURCE_USAGE, timeout=10)

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert len(data.keys()) > 0, f"⛔{test_name} - 데이터 없음"

    print(f"✅{test_name} - 조회 성공")

# HM_002
def test_hm002_resource_usage_no_auth_header_401(api_client):
    test_name = "test_hm002_resource_usage_no_auth_header_401"

    headers = copy.deepcopy(api_client.base_headers)
    headers.pop("Authorization", None)

    response = requests.get(
        RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code == 401, f"⛔{test_name} - 401 미반환"

    print(f"✅{test_name} - 조회 실패")

# HM_003
def test_hm003_resource_usage_invalid_token_401(api_client):
    test_name = "test_hm003_resource_usage_invalid_token_401"

    headers = copy.deepcopy(api_client.base_headers)
    headers["Authorization"] = "Bearer invalid_token"

    response = requests.get(
        RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code in [401, 403], f"⛔{test_name} - 401/403 미반환"

    print(f"✅{test_name} - 조회 실패")

# HM_004
def test_hm004_virtual_machine_list_success(api_client):
    test_name = "test_hm004_virtual_machine_list_success"

    response = api_client.get(
        VIRTUAL_MACHINE,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert len(data) >= 0, f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")

# HM_005
def test_hm005_virtual_machine_allocation_success(api_client):
    test_name = "test_hm005_virtual_machine_allocation_success"

    response = api_client.get(
        VM_ALLOCATION,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()

    if isinstance(data, list):
        assert len(data) > 0, f"⛔{test_name} - 데이터 없음"
    else:
        assert len(data.keys()) > 0, f"⛔{test_name} - 데이터 없음"

    print(f"✅{test_name} - 조회 성공")

# HM_006
def test_hm006_block_storage_list_success(api_client):
    test_name = "test_hm006_block_storage_list_success"

    response = api_client.get(
        BLOCK_STORAGE,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert len(data) >= 0, f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")

# HM_007
def test_hm007_notice_list_success(api_client):
    test_name = "test_hm007_notice_list_success"

    response = api_client.get(
        NOTICE,
        params={"count": 100},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert len(data) >= 0, f"⛔{test_name} - 응답 오류"

    print(f"✅{test_name} - 조회 성공")
