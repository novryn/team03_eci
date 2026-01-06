from src.utils.endpoints import Endpoints


# HM_001
def test_hm_001_resource_usage_success(api_client):
    response = api_client.get(Endpoints.RESOURCE_USAGE, timeout=10)
    assert response.status_code == 200, \
        "⛔test_hm_001_resource_usage_success - 조회 실패"

    data = response.json()
    assert isinstance(data, dict), \
        "⛔test_hm_001_resource_usage_success - Response Body 형식 오류"

    assert "compute" in data, \
        "⛔test_hm_001_resource_usage_success - 'compute' 정보 누락"
    assert "storage" in data, \
        "⛔test_hm_001_resource_usage_success - 'storage' 정보 누락"

    compute = data["compute"]
    assert "vcpu" in compute, \
        "⛔test_hm_001_resource_usage_success - 'compute.vcpu' 누락"
    assert "memory" in compute, \
        "⛔test_hm_001_resource_usage_success - 'compute.memory' 누락"

    storage = data["storage"]
    assert "block_storage_capacity" in storage, \
        "⛔test_hm_001_resource_usage_success - 'storage.block_storage_capacity' 누락"
    assert "object_storage_capacity" in storage, \
        "⛔test_hm_001_resource_usage_success - 'storage.object_storage_capacity' 누락"


# HM_002
def test_hm_002_resource_usage_no_auth_header_fail(api_client):
    headers = {
        "Content-Type": "application/json",
    }

    response = api_client.session.get(
        Endpoints.RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code == 401, \
        "⛔test_hm_002_resource_usage_no_auth_header_fail - 401 미반환"


# HM_003
def test_hm_003_resource_usage_invalid_token_fail(api_client):
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer invalid_token",
    }

    response = api_client.session.get(
        Endpoints.RESOURCE_USAGE,
        headers=headers,
        timeout=10,
    )

    assert response.status_code in (401, 403), \
        "⛔test_hm_003_resource_usage_invalid_token_fail - 인증 실패 코드 미반환"


# HM_004 - 활성 가상머신 카드 조회
def test_hm_004_virtual_machine_list_success(api_client):
    response = api_client.get(
        Endpoints.VIRTUAL_MACHINE,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, \
        "⛔test_hm_004_virtual_machine_list_success - 조회 실패"

    data = response.json()
    assert isinstance(data, list), \
        "⛔test_hm_004_virtual_machine_list_success - Response Body는 배열(list)이어야 함"

    if data:
        assert isinstance(data[0], dict), \
            "⛔test_hm_004_virtual_machine_list_success - 목록의 요소는 dict 형태여야 함"


# HM_005 - 가상머신 리소스 정보 카드 조회
def test_hm_005_virtual_machine_allocation_success(api_client):
    response = api_client.get(
        Endpoints.VM_ALLOCATION,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, \
        "⛔test_hm_005_virtual_machine_allocation_success - 조회 실패"

    data = response.json()
    assert isinstance(data, (list, dict)), \
        "⛔test_hm_005_virtual_machine_allocation_success - Response 형식 오류"

    expected_keys = ["id", "created"]

    if isinstance(data, list) and data:
        for key in expected_keys:
            assert key in data[0], \
                f"⛔test_hm_005_virtual_machine_allocation_success - '{key}' 필드 누락"
    elif isinstance(data, dict):
        for key in expected_keys:
            assert key in data, \
                f"⛔test_hm_005_virtual_machine_allocation_success - '{key}' 필드 누락"


# HM_006 - 스토리지 현황 카드 조회
def test_hm_006_block_storage_list_success(api_client):
    response = api_client.get(
        Endpoints.BLOCK_STORAGE,
        params={"count": 50},
        timeout=10,
    )

    assert response.status_code == 200, \
        "⛔test_hm_006_block_storage_list_success - 조회 실패"

    data = response.json()
    assert isinstance(data, list), \
        "⛔test_hm_006_block_storage_list_success - Response Body는 배열(list)이어야 함"

    if data:
        assert isinstance(data[0], dict), \
            "⛔test_hm_006_block_storage_list_success - 목록의 요소는 dict 형태여야 함"


# HM_007 - 공지사항 카드 조회
def test_hm_007_notice_list_success(api_client):
    response = api_client.get(
        Endpoints.NOTICE,
        params={"count": 100},
        timeout=10,
    )

    assert response.status_code == 200, \
        "⛔test_hm_007_notice_list_success - 조회 실패"

    data = response.json()
    assert isinstance(data, list), \
        "⛔test_hm_007_notice_list_success - Response Body는 공지사항 목록(list)이어야 함"

    if data:
        assert isinstance(data[0], dict), \
            "⛔test_hm_007_notice_list_success - 목록의 요소는 dict 형태여야 함"
