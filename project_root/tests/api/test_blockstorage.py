import requests
from src.utils.endpoints import Endpoints

ZONE_ID = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"

def test_BLK001_block_storage_list(get_list):
    rseponse_body = get_list(
        Endpoints.BLOCK_STORAGE,
        params={"skip": 0, "count": 20}
    )
    assert len(rseponse_body) > 0, "⛔ 생성된 블록 스토리지가 없음"

    required_fields = ["id", "name", "size_gib", "status"]

    for storage in rseponse_body:
        for field in required_fields:
            assert field in storage, "⛔test_BLK001_block_storage_list - 목록 조회 실패"
    print("✅test_BLK001_block_storage_list - 목록 조회 성공")


def test_BLK004_block_storage_list_id(get_list):
    # 블록스토리지 id 추출
    ids = get_list(Endpoints.BLOCK_STORAGE)
    id_uuid = ids[0]["id"]

    # 요청
    response = get_list(f"{Endpoints.BLOCK_STORAGE}/{id_uuid}")
    # 검증
    assert response["id"] == id_uuid,"⛔test_BLK004_block_storage_list_id - ID 조회 실패"
    print(response["id"],id_uuid)
    print("✅test_BLK004_block_storage_list_id - ID 조회 성공")


def test_BLK005_create_nondisk(create_block_storage):
    # 요청
    payload = {
        "name": "team3_post_nondisk",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    response = create_block_storage(payload)
    
    # 검증
    assert response.status_code == 200,"⛔test_BLK005_create_nondisk - 상태코드 에러"

    storage_response = response.json()
    assert "id" in storage_response, "⛔test_BLK005_create_nondisk - 빈 디스크 블록스토리지 생성 실패"
    print("✅test_BLK005_create_nondisk - 빈 디스크 블록스토리지 생성 성공")


def test_BLK006_create_image(get_list,create_block_storage):
    # 실제 사용되고 있는 이미지 UUID 추출
    images = get_list(Endpoints.BLOCK_STORAGE)
    image_uuid = images[0]["image_id"]

    # post 요청
    payload = {
        "name": "team3_post_image",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": image_uuid,
        "snapshot_id": None
    }
    response = create_block_storage(payload)

    # 검증
    response_body = response.json()
    assert "id" in response_body, "⛔test_BLK005_create_image - 이미지 블록스토리지 생성 실패"
    print("✅test_BLK005_create_image - 이미지 블록스토리지 생성 성공")


def test_BLK007_create_snapshot(get_list,create_block_storage):
    # 스냅샷 UUID 추출
    snapshots = get_list(Endpoints.SNAPSHOT)
    snapshot_uuid = snapshots[0]["id"]

    # post 요청
    payload = {
        "name": "team3_post_snapshot",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": snapshot_uuid
    }
    response = create_block_storage(payload)   

    # 검증
    response_body = response.json()
    assert "id" in response_body, "⛔test_BLK005_create_snapshot - 스냅샷 블록스토리지 생성 실패"
    print("✅test_BLK005_create_snapshot - 스냅샷 블록스토리지 생성 성공")


def test_BLK009_create_storge_missingName(create_block_storage):
    payload = {
        "name": None,
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    response = create_block_storage(payload)

    assert response.status_code == 422,"⛔test_BLK008_create_storge_missingName - Name 누락 요청 차단 실패"
    print("✅test_BLK008_create_storge_missingName - 누락 요청 정상 차단 성공")


def test_BLK015_patch_machineId(get_list,create_block_storage,wait,patch_block_storage):
    #연결할 VM 추출
    vms = get_list(Endpoints.VIRTUAL_MACHINE)
    vm_uuid = vms[0]["id"]

    # PATCH 할 블록스토리지 생성
    payload = {
        "name": "team3_patch_vm",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    post_response = create_block_storage(payload).json()
    storage_id = post_response["id"]

    # PATCH 전에 storage status == prepared 될 때까지 대기
    wait(
        lambda: get_list(
            f"{Endpoints.BLOCK_STORAGE}/{storage_id}"
        ).get("status") == "prepared"
    )
    
    # PATCH 요청
    patch_body = patch_block_storage(storage_id, vm_uuid)

    #GET 재조회로 실제 변경 검증
    get_response = get_list(f"{Endpoints.BLOCK_STORAGE}/{storage_id}")
    assert get_response["attached_machine_id"] == vm_uuid,"⛔test_BLK014_patch_machineId - PATCH + GET 검증 실패"
    print("✅test_BLK014_patch_machineId - PATCH + GET 검증 성공")


def test_BLK019_delete_blockstorage(create_block_storage,wait,get_list,api_client):
    # 삭제할 블록스토리지 생성
    payload = {
        "name": "team3_delete",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    post_response = create_block_storage(payload).json()
    storage_id = post_response["id"]

    wait(
        lambda: get_list(
            f"{Endpoints.BLOCK_STORAGE}/{storage_id}"
        ).get("status") == "prepared"
    )

    # delete 요청
    response = api_client.delete(
        Endpoints.BLOCK_STORAGE/{storage_id}
    ) 
    response_body = response.json()

    assert response_body["status"] == "deleting", "⛔test_BLK019_delete_blockstorage - 삭제 실패"
    print("✅test_BLK019_delete_blockstorage - 삭제 성공")