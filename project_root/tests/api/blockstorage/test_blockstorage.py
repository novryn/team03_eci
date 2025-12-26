import requests
from src.utils.endpoints import Endpoints

ZONE_ID = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"

def test_BLK001_block_storage_list(get_list,create_block_storage,delete_request):
    # 조회 할 블록스토리지 생성
    payload = {
        "name": "team3_list",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    post_response = create_block_storage(payload)
    storage_id = post_response["id"] 

    # 전체 조회
    rseponse_body = get_list(
        Endpoints.BLOCK_STORAGE,
        params={"skip": 0, "count": 20}
    )

    required_fields = ["id", "name", "size_gib", "status"]

    for storage in rseponse_body:
        for field in required_fields:
            assert field in storage, "⛔test_BLK001_block_storage_list - 목록 조회 실패"
    print("✅test_BLK001_block_storage_list - 목록 조회 성공")

    # 리소스 정리
    del_res = delete_request(
        f"{Endpoints.BLOCK_STORAGE}/{storage_id}"
    )


def test_BLK004_block_storage_list_id(get_list,create_block_storage,delete_request):
    # id 조회 할 블록스토리지 생성
    payload = {
        "name": "team3_list_id",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    post_response = create_block_storage(payload)
    storage_id = post_response["id"]

    # 요청
    response = get_list(f"{Endpoints.BLOCK_STORAGE}/{storage_id}")

    # 검증
    assert response["id"] == storage_id,"⛔test_BLK004_block_storage_list_id - ID 조회 실패"
    print("✅test_BLK004_block_storage_list_id - ID 조회 성공")

    # 리소스 정리
    del_res = delete_request(
        f"{Endpoints.BLOCK_STORAGE}/{storage_id}"
    )


def test_BLK005_create_nondisk(create_block_storage,delete_request):
    # 생성 요청
    payload = {
        "name": "team3_post_nondisk",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    creat_response = create_block_storage(payload)
    creat_id = creat_response["id"]
    
    # 검증
    assert "id" in creat_response, "⛔test_BLK005_create_nondisk - 빈 디스크 블록스토리지 생성 실패"
    print("✅test_BLK005_create_nondisk - 빈 디스크 블록스토리지 생성 성공")

    # 리소스 정리
    del_res = delete_request(
        f"{Endpoints.BLOCK_STORAGE}/{creat_id}"
    )


def test_BLK006_create_image(create_block_storage,delete_request):
    # post 요청
    payload = {
        "name": "team3_post_image",
        "zone_id": ZONE_ID,
        "size_gib": 30,
        "dr": False,
        "image_id": "9e6454a3-8e45-4f8c-89e7-2b156b239898",
        "snapshot_id": None
    }
    response = create_block_storage(payload)

    # 검증
    assert "id" in response, "⛔test_BLK006_create_image - 이미지 블록스토리지 생성 실패"
    print("✅test_BLK006_create_image - 이미지 블록스토리지 생성 성공")

    # 리소스 정리
    del_res = delete_request(
        f"{Endpoints.BLOCK_STORAGE}/{response["id"]}"
    )


def test_BLK007_create_snapshot(get_list,create_block_storage,delete_request):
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
    assert "id" in response, "⛔test_BLK007_create_snapshot - 스냅샷 블록스토리지 생성 실패"
    print("✅test_BLK007_create_snapshot - 스냅샷 블록스토리지 생성 성공")

    # 리소스 정리
    del_res = delete_request(
        f"{Endpoints.BLOCK_STORAGE}/{response["id"]}"
    )


def test_BLK009_create_storge_missingName(api_client):
    payload = {
        "name": None,
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    response = api_client.post(
            Endpoints.BLOCK_STORAGE,
            json=payload
    )

    assert response.status_code == 422,"⛔test_BLK008_create_storge_missingName - Name 누락 요청 차단 실패"
    print("✅test_BLK008_create_storge_missingName - 누락 요청 정상 차단 성공")


def test_BLK015_patch_machineId(get_list,create_block_storage,wait,patch_block_storage,delete_request):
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
    post_response = create_block_storage(payload)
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
    assert get_response["attached_machine_id"] == vm_uuid,"⛔test_BLK014_patch_machineId - 블록스토리지 수정 성공"
    print("✅test_BLK014_patch_machineId - 블록스토리지 수정 성공")

    # 리소스 정리
    del_vm = None
    patch_body = patch_block_storage(storage_id, del_vm)
    del_res = delete_request(
        f"{Endpoints.BLOCK_STORAGE}/{storage_id}"
    )


def test_BLK019_delete_blockstorage(create_block_storage,wait,get_list,delete_request):
    # 삭제할 블록스토리지 생성
    payload = {
        "name": "team3_delete",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    post_response = create_block_storage(payload)
    storage_id = post_response["id"]

    wait(
        lambda: get_list(
            f"{Endpoints.BLOCK_STORAGE}/{storage_id}"
        ).get("status") == "prepared"
    )

    # delete 요청
    del_res = delete_request(
        f"{Endpoints.BLOCK_STORAGE}/{storage_id}"
    )
    assert del_res["status"] == "deleting", "⛔test_BLK019_delete_blockstorage - 삭제 실패"
    print("✅test_BLK019_delete_blockstorage - 삭제 성공")


def test_BLK020_snapshot_list(create_snapshot,get_list):
    # 조회 할 스냅샷 생성
    snapshot = create_snapshot

    # 조회
    ss_list = get_list(Endpoints.SNAPSHOT)

    # 검증
    assert len(ss_list) > 0, "⛔ 스냅샷 목록이 비어 있음"

    required_fields = ["id", "name", "size_gib", "status","block_storage_id"]
    for snapshots in ss_list:
        for field in required_fields:
            assert field in snapshots, "⛔test_BLK020_snapshot_list - 스냅샷 목록 조회 실패"
    print("✅test_BLK020_snapshot_list - 스냅샷 목록 조회 성공")


def test_BLK021_snapshot_list_id(create_snapshot,get_list):
    # 조회 할 스냅샷 생성
    snapshot = create_snapshot
    snapshot_id = create_snapshot["snapshot"]["id"]

    # 조회
    ss_list = get_list(f"{Endpoints.SNAPSHOT}/{snapshot_id}")

    # 검증
    assert ss_list["id"] == snapshot_id,"⛔test_BLK021_snapshot_list_id - 스냅샷 ID 조회 실패"
    print("✅test_BLK021_snapshot_list_id - 스냅샷 ID 조회 성공")


def test_BLK022_snapshot_create(create_snapshot):
    snapshot = create_snapshot
    response_body = create_snapshot["snapshot"]

    assert "id" in response_body,"⛔test_BLK022_snapshot_create - 스냅샷 생성 실패"
    print("✅test_BLK022_snapshot_create - 스냅샷 생성 성공")


def test_BLK024_snapshot_patch(create_snapshot,api_client):
    snapshot = create_snapshot
    snapshot_id = create_snapshot["snapshot"]["id"]

    response = api_client.patch(
        f"{Endpoints.SNAPSHOT}/{snapshot_id}",
        json={"name": "team03_patched_snapshot"}
    ).json()

    assert "id" in response,"⛔test_BLK024_snapshot_patch - 스냅샷 수정 실패"
    print("✅test_BLK024_snapshot_patch - 스냅샷 수정 성공")


def test_BLK025_snapshot_delete(create_snapshot,delete_request,wait,get_list):
    snapshot = create_snapshot
    snapshot_id = snapshot["snapshot"]["id"]

    del_snp = delete_request(f"{Endpoints.SNAPSHOT}/{snapshot_id}")

    wait(
        lambda: get_list(
            f"{Endpoints.SNAPSHOT}/{snapshot_id}"
        ).get("status") == "deleted"
    )

    delete_request(f"{Endpoints.BLOCK_STORAGE}/{snapshot_id}")

    assert del_snp["status"] == "deleting", "⛔test_BLK024_snapshot_delete - 스냅샷 삭제 실패"
    print("✅test_BLK024_snapshot_delete - 스냅샷 삭제 성공")


def test_BLK026_scheduler_list(create_snapshot_scheduler,get_list):
    scheduler = create_snapshot_scheduler

    # 조회
    scheduler_list = get_list(Endpoints.SCHEDULER)

    # 검증
    assert len(scheduler_list) > 0, "⛔ 스냅샷 목록이 비어 있음"

    required_fields = ["name", "cron_expression", "max_snapshots","block_storage_id"]
    for snapshots in scheduler_list:
        for field in required_fields:
            assert field in snapshots, "⛔test_BLK026_scheduler_list - 스냅샷 목록 조회 실패"
    print("✅test_BLK026_scheduler_list - 스냅샷 목록 조회 성공")


def test_BLK027_scheduler_list_id(create_snapshot_scheduler,get_list):
    scheduler = create_snapshot_scheduler
    scheduler_id = scheduler["scheduler"]["id"]

    # 조회
    scheduler_list = get_list(f"{Endpoints.SCHEDULER}/{scheduler_id}")

    # 검증
    assert len(scheduler_list) > 0, "⛔ 스냅샷 스케줄러 목록이 비어 있음"
    assert scheduler_list["id"] == scheduler_id,"⛔test_BLK027_scheduler_list - 스냅샷 스케줄러 ID 조회 실패"
    print("✅test_BLK027_scheduler_list - 스냅샷 스케줄러 ID 조회 성공")


def test_BLK029_scheduler_create(create_snapshot_scheduler):
    scheduler = create_snapshot_scheduler
    response_body = scheduler["scheduler"]

    assert "id" in response_body,"⛔test_BLK029_scheduler_create - 스냅샷 스케줄러 생성 실패"
    print("✅test_BLK029_scheduler_create - 스냅샷 스케줄러 생성 성공")


def test_BLK030_scheduler_patch(create_snapshot_scheduler,api_client):
    scheduler = create_snapshot_scheduler
    scheduler_id = scheduler["scheduler"]["id"]

    response = api_client.patch(
        f"{Endpoints.SCHEDULER}/{scheduler_id}",
        json={"name": "team03_patched_scheduler"}
    ).json()

    assert "id" in response,"⛔test_BLK030_scheduler_patch - 스냅샷 스케줄러 수정 실패"
    print("✅test_BLK030_scheduler_patch - 스냅샷 스케줄러 수정 성공")


def test_BLK031_scheduler_delete(create_snapshot_scheduler,delete_request,wait,get_list):
    scheduler = create_snapshot_scheduler
    scheduler_id = scheduler["scheduler"]["id"]

    del_snp = delete_request(f"{Endpoints.SCHEDULER}/{scheduler_id}")

    assert del_snp["status"] == "deleted", "⛔test_BLK031_scheduler_delete - 스냅샷 스케줄러 삭제 실패"
    print("✅test_BLK031_scheduler_delete - 스냅샷 스케줄러 삭제 성공")


