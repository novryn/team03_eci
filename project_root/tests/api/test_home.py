import copy
import requests
from src.utils.endpoints import Endpoints

# HM_001
def test_hm_001_resource_usage_success(api_client):
    test_name = "test_hm_001_resource_usage_success"

    response = api_client.get(Endpoints.RESOURCE_USAGE, timeout=10)
    assert response.status_code == 200, f"⛔{test_name} - 조회 실패 (status={response.status_code})"

    data = response.json()
    assert isinstance(data, dict), f"⛔{test_name} - Response Body 형식 오류"

    assert "compute" in data, f"⛔{test_name} - 'compute' 정보 누락"
    assert "storage" in data, f"⛔{test_name} - 'storage' 정보 누락"

    compute = data["compute"]
    assert "vcpu" in compute, f"⛔{test_name} - 'compute.vcpu' 누락"
    assert "memory" in compute, f"⛔{test_name} - 'compute.memory' 누락"

    storage = data["storage"]
    assert "block_storage_capacity" in storage, f"⛔{test_name} - 'storage.block_storage_capacity' 누락"
    assert "object_storage_capacity" in storage, f"⛔{test_name} - 'storage.object_storage_capacity' 누락"

    print(f"✅{test_name} - 리소스 현황 조회 성공")


# HM_002
def test_hm_002_resource_usage_no_auth_header_fail(api_client):
    test_name = "test_hm_002_resource_usage_no_auth_header_fail"

    headers = copy.deepcopy(api_client.base_headers)
    headers.pop("Authorization", None)

    response = requests.get(
        Endpoints.RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code == 401, f"⛔{test_name} - 401 미반환"
    print(f"✅{test_name} - 조회 실패")


# HM_003
def test_hm_003_resource_usage_invalid_token_fail(api_client):
    test_name = "test_hm_003_resource_usage_invalid_token_fail"

    headers = copy.deepcopy(api_client.base_headers)
    headers["Authorization"] = "Bearer invalid_token"

    response = requests.get(
        Endpoints.RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code in [401, 403], f"⛔{test_name} - 401/403 미반환"
    print(f"✅{test_name} - 조회 실패")


# HM_004 - 활성 가상머신 카드 조회
def test_hm_004_virtual_machine_list_success(api_client):
    test_name = "test_hm_004_virtual_machine_list_success"

    response = api_client.get(
        Endpoints.VIRTUAL_MACHINE,
        params={"count": 50},
        timeout=10,
    )
    assert response.status_code == 200, f"⛔{test_name} - 조회 실패 (status={response.status_code})"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - Response Body는 배열(list)이어야 함"

    if len(data) > 0:
        assert isinstance(data[0], dict), f"⛔{test_name} - 목록의 요소는 dict 형태여야 함"

    print(f"✅{test_name} - 조회 성공")


# HM_005 - 가상머신 리소스 정보 카드 조회
def test_hm_005_virtual_machine_allocation_success(api_client):
    test_name = "test_hm_005_virtual_machine_allocation_success"

    response = api_client.get(
        Endpoints.VM_ALLOCATION,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

    data = response.json()
    assert isinstance(data, (list, dict)), f"⛔{test_name} - Response 형식 오류"

    expected_keys = ["id", "created"]

    if isinstance(data, list) and data:
        for k in expected_keys:
            assert k in data[0], f"⛔{test_name} - '{k}' 필드 누락"
    elif isinstance(data, dict):
        for k in expected_keys:
            assert k in data, f"⛔{test_name} - '{k}' 필드 누락"

    print(f"✅{test_name} - 조회 성공")


# HM_006 - 스토리지 현황 카드 조회
def test_hm_006_block_storage_list_success(api_client):
    test_name = "test_hm_006_block_storage_list_success"

    response = api_client.get(
        Endpoints.BLOCK_STORAGE,
        params={"count": 50},
        timeout=10,
    )
    assert response.status_code == 200, f"⛔{test_name} - 조회 실패 (status={response.status_code})"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - Response Body는 배열(list)이어야 함"

    if len(data) > 0:
        assert isinstance(data[0], dict), f"⛔{test_name} - 목록의 요소는 dict 형태여야 함"

    print(f"✅{test_name} - 조회 성공")


# HM_007 - 공지사항 카드 조회
def test_hm_007_notice_list_success(api_client):
    test_name = "test_hm_007_notice_list_success"

    response = api_client.get(
        Endpoints.NOTICE,
        params={"count": 100},
        timeout=10,
    )
    assert response.status_code == 200, f"⛔{test_name} - 조회 실패 (status={response.status_code})"

    data = response.json()
    assert isinstance(data, list), f"⛔{test_name} - Response Body는 공지사항 목록(list)이어야 함"

    if len(data) > 0:
        assert isinstance(data[0], dict), f"⛔{test_name} - 목록의 요소는 dict 형태여야 함"

    print(f"✅{test_name} - 조회 성공")
