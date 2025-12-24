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
    assert response.status_code == 200, f"⛔{test_name} - 조회 실패 (status={response.status_code})"

    data = response.json()
    assert isinstance(data, dict), f"⛔{test_name} - Response Body 형식 오류"

    # 실제 응답 최상위 키 기준
    assert "compute" in data, f"⛔{test_name} - 'compute' 정보 누락"
    assert "storage" in data, f"⛔{test_name} - 'storage' 정보 누락"

    # CPU/메모리: compute 내부 필드
    compute = data["compute"]
    assert "vcpu" in compute, f"⛔{test_name} - 'compute.vcpu' 누락"
    assert "memory" in compute, f"⛔{test_name} - 'compute.memory' 누락"

    # 스토리지 내부 필드(최소 1~2개만 검증)
    storage = data["storage"]
    assert "block_storage_capacity" in storage, f"⛔{test_name} - 'storage.block_storage_capacity' 누락"
    assert "object_storage_capacity" in storage, f"⛔{test_name} - 'storage.object_storage_capacity' 누락"

    print(f"✅{test_name} - 리소스 현황 조회 성공")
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

# # HM_004
# def test_hm004_virtual_machine_list_success(api_client):
#     test_name = "test_hm004_virtual_machine_list_success"

#     response = api_client.get(
#         VIRTUAL_MACHINE,
#         params={"count": 50},
#         timeout=10,
#     )

#     assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

#     data = response.json()
#     assert len(data) >= 0, f"⛔{test_name} - 응답 오류"

#     print(f"✅{test_name} - 조회 성공")

# # HM_005
# def test_hm005_virtual_machine_allocation_success(api_client):
#     test_name = "test_hm005_virtual_machine_allocation_success"

#     response = api_client.get(
#         VM_ALLOCATION,
#         params={"count": 50},
#         timeout=10,
#     )

#     assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

#     data = response.json()

#     if isinstance(data, list):
#         assert len(data) > 0, f"⛔{test_name} - 데이터 없음"
#     else:
#         assert len(data.keys()) > 0, f"⛔{test_name} - 데이터 없음"

#     print(f"✅{test_name} - 조회 성공")

# # HM_006
# def test_hm006_block_storage_list_success(api_client):
#     test_name = "test_hm006_block_storage_list_success"

#     response = api_client.get(
#         BLOCK_STORAGE,
#         params={"count": 50},
#         timeout=10,
#     )

#     assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

#     data = response.json()
#     assert len(data) >= 0, f"⛔{test_name} - 응답 오류"

#     print(f"✅{test_name} - 조회 성공")

# # HM_007
# def test_hm007_notice_list_success(api_client):
#     test_name = "test_hm007_notice_list_success"

#     response = api_client.get(
#         NOTICE,
#         params={"count": 100},
#         timeout=10,
#     )

#     assert response.status_code == 200, f"⛔{test_name} - 조회 실패"

#     data = response.json()
#     assert len(data) >= 0, f"⛔{test_name} - 응답 오류"

#     print(f"✅{test_name} - 조회 성공")
# HM_004 - 활성 가상머신 카드 조회
def test_hm004_virtual_machine_list_success(api_client):
    test_name = "test_hm004_virtual_machine_list_success"

    response = api_client.get(
        VIRTUAL_MACHINE,
        params={"count": 50},
        timeout=10,
    )
    assert response.status_code == 200, f"⛔{test_name} - 조회 실패 (status={response.status_code})"

    data = response.json()

    # 기대결과: Response Body가 배열 형태로 반환
    assert isinstance(data, list), f"⛔{test_name} - Response Body는 배열(list)이어야 함"

    # 선택(권장): 배열 요소 구조 최소 검증
    if len(data) > 0:
        assert isinstance(data[0], dict), f"⛔{test_name} - 목록의 요소는 dict 형태여야 함"

    print(f"✅{test_name} - 조회 성공")


# HM_005 - 가상머신 리소스 정보 카드 조회
def test_hm005_virtual_machine_allocation_success(api_client):
    test_name = "test_hm005_virtual_machine_allocation_success"

    response = api_client.get(
        VM_ALLOCATION,
        params={"count": 50},
        timeout=10,
    )
    assert response.status_code == 200, f"⛔{test_name} - 조회 실패 (status={response.status_code})"

    data = response.json()

    # 기대결과: CPU/메모리 등 리소스 관련 필드가 포함된 Response Body 반환
    # (API가 list일 수도, dict일 수도 있어서 둘 다 허용)
    assert isinstance(data, (list, dict)), f"⛔{test_name} - Response Body 형식 오류 (list/dict 예상)"

    # 데이터가 list인 경우: 첫 요소에 리소스 필드가 있는지
    resource_keys = ["cpu", "memory"]  # 필요하면 "gpu", "storage" 등 추가

    if isinstance(data, list):
        # 목록형이면 0건도 정상일 수 있어 len>0 강제는 하지 않음 (원하면 >0로 바꿔도 됨)
        if len(data) > 0 and isinstance(data[0], dict):
            for k in resource_keys:
                assert k in data[0], f"⛔{test_name} - '{k}' 리소스 필드 누락"
    else:  # dict
        for k in resource_keys:
            assert k in data, f"⛔{test_name} - '{k}' 리소스 필드 누락"

    print(f"✅{test_name} - 조회 성공")


# HM_006 - 스토리지 현황 카드 조회
def test_hm006_block_storage_list_success(api_client):
    test_name = "test_hm006_block_storage_list_success"

    response = api_client.get(
        BLOCK_STORAGE,
        params={"count": 50},
        timeout=10,
    )
    assert response.status_code == 200, f"⛔{test_name} - 조회 실패 (status={response.status_code})"

    data = response.json()

    # 기대결과: 스토리지 정보가 배열 형태로 반환
    assert isinstance(data, list), f"⛔{test_name} - Response Body는 배열(list)이어야 함"

    if len(data) > 0:
        assert isinstance(data[0], dict), f"⛔{test_name} - 목록의 요소는 dict 형태여야 함"

    print(f"✅{test_name} - 조회 성공")


# HM_007 - 공지사항 카드 조회
def test_hm007_notice_list_success(api_client):
    test_name = "test_hm007_notice_list_success"

    response = api_client.get(
        NOTICE,
        params={"count": 100},
        timeout=10,
    )
    assert response.status_code == 200, f"⛔{test_name} - 조회 실패 (status={response.status_code})"

    data = response.json()

    # 기대결과: 공지사항 목록이 Response Body에 포함
    # (보통 list로 오므로 list 기준으로 검증)
    assert isinstance(data, list), f"⛔{test_name} - Response Body는 공지사항 목록(list)이어야 함"

    # 선택(권장): 목록 요소 필드 최소 검증 (API에 따라 키 이름 다를 수 있어 필요시 수정)
    if len(data) > 0:
        assert isinstance(data[0], dict), f"⛔{test_name} - 목록의 요소는 dict 형태여야 함"
        # 예: title/content/created_at 같은 키가 실제로 있으면 아래 중 1~2개만 체크
        # assert "title" in data[0], f"⛔{test_name} - 'title' 필드 누락"

    print(f"✅{test_name} - 조회 성공")

