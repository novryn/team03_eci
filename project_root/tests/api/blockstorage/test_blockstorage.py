import requests
from src.utils.endpoints import Endpoints

ZONE_ID = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"

def test_blk001_block_storage_list(get_list, create_block_storage):
    payload = {
        "name": "team3_list",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    storage = create_block_storage(payload)

    response_body = get_list(
        Endpoints.BLOCK_STORAGE,
        params={"skip": 0, "count": 20}
    )

    required_fields = ["id", "name", "size_gib", "status"]
    for s in response_body:
        for field in required_fields:
            assert field in s, "⛔ test_blk001_block_storage_list - 목록 조회 실패"

    print("✅ test_blk001_block_storage_list - 목록 조회 성공")


def test_blk004_block_storage_list_id(get_list, create_block_storage):
    payload = {
        "name": "team3_list_id",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    storage = create_block_storage(payload)

    response = get_list(f"{Endpoints.BLOCK_STORAGE}/{storage['id']}")
    assert response["id"] == storage["id"], "⛔ test_blk004_block_storage_list_id - ID 조회 실패"
    print("✅ test_blk004_block_storage_list_id - ID 조회 성공")


def test_blk005_create_nondisk(create_block_storage):
    payload = {
        "name": "team3_post_nondisk",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    storage = create_block_storage(payload)

    assert "id" in storage, "⛔ test_blk005_create_nondisk - 빈 디스크 블록스토리지 생성 실패"
    print("✅ test_blk005_create_nondisk - 빈 디스크 블록스토리지 생성 성공")


def test_blk006_create_image(create_block_storage):
    payload = {
        "name": "team3_post_image",
        "zone_id": ZONE_ID,
        "size_gib": 30,
        "dr": False,
        "image_id": "9e6454a3-8e45-4f8c-89e7-2b156b239898",
        "snapshot_id": None
    }
    storage = create_block_storage(payload)
    
    assert "id" in storage, "⛔ test_blk006_create_image - 이미지 블록스토리지 생성 실패"
    print("✅ test_blk006_create_image - 이미지 블록스토리지 생성 성공")


def test_blk007_create_snapshot(get_list,create_snapshot):
    snapshot = create_snapshot
    response= create_snapshot["snapshot"]

    # 검증
    assert "id" in response, "⛔test_blk007_create_snapshot - 스냅샷 블록스토리지 생성 실패"
    print("✅test_blk007_create_snapshot - 스냅샷 블록스토리지 생성 성공")


def test_blk009_create_storge_missingName(api_client):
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
    assert response.status_code == 422, "⛔ test_blk009_create_storge_missingName - Name 누락 요청 차단 실패"
    print("✅ test_blk009_create_storge_missingName - 누락 요청 정상 차단 성공")


def test_blk015_patch_machineId(get_list, create_block_storage, wait, patch_block_storage):
    vms = get_list(Endpoints.VIRTUAL_MACHINE)
    vm_uuid = vms[0]["id"]

    payload = {
        "name": "team3_patch_vm",
        "zone_id": ZONE_ID,
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    storage = create_block_storage(payload)
    storage_id = storage["id"]

    wait(
        lambda: get_list(f"{Endpoints.BLOCK_STORAGE}/{storage_id}").get("status") == "prepared"
    )

    patch_block_storage(storage_id, vm_uuid)

    get_response = get_list(f"{Endpoints.BLOCK_STORAGE}/{storage_id}")
    assert get_response["attached_machine_id"] == vm_uuid, "⛔ test_blk015_patch_machineId - 블록스토리지 수정 실패"
    print("✅ test_blk015_patch_machineId - 블록스토리지 수정 성공")

    # PATCH 해제
    patch_block_storage(storage_id, None)


def test_blk019_delete_blockstorage(create_block_storage,wait,get_list,delete_request):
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
    assert del_res["status"] == "deleting", "⛔test_blk019_delete_blockstorage - 블록스토리지 삭제 실패"
    print("✅test_blk019_delete_blockstorage - 블록스토리지 삭제 성공")


def test_blk020_snapshot_list(create_snapshot,get_list):
    # 조회 할 스냅샷 생성
    snapshot = create_snapshot

    # 조회
    ss_list = get_list(Endpoints.SNAPSHOT)

    # 검증
    assert len(ss_list) > 0, "⛔ 스냅샷 목록이 비어 있음"

    required_fields = ["id", "name", "size_gib", "status","block_storage_id"]
    for snapshots in ss_list:
        for field in required_fields:
            assert field in snapshots, "⛔test_blk020_snapshot_list - 스냅샷 목록 조회 실패"
    print("✅test_blk020_snapshot_list - 스냅샷 목록 조회 성공")


def test_blk021_snapshot_list_id(create_snapshot,get_list):
    # 조회 할 스냅샷 생성
    snapshot = create_snapshot
    snapshot_id = create_snapshot["snapshot"]["id"]

    # 조회
    ss_list = get_list(f"{Endpoints.SNAPSHOT}/{snapshot_id}")

    # 검증
    assert ss_list["id"] == snapshot_id,"⛔test_blk021_snapshot_list_id - 스냅샷 ID 조회 실패"
    print("✅test_blk021_snapshot_list_id - 스냅샷 ID 조회 성공")


def test_blk022_snapshot_create(create_snapshot):
    snapshot = create_snapshot
    response_body = create_snapshot["snapshot"]

    assert "id" in response_body,"⛔test_blk022_snapshot_create - 스냅샷 생성 실패"
    print("✅test_blk022_snapshot_create - 스냅샷 생성 성공")


def test_blk024_snapshot_patch(create_snapshot,api_client):
    snapshot = create_snapshot
    snapshot_id = create_snapshot["snapshot"]["id"]

    response = api_client.patch(
        f"{Endpoints.SNAPSHOT}/{snapshot_id}",
        json={"name": "team03_patched_snapshot"}
    ).json()

    assert "id" in response,"⛔test_blk024_snapshot_patch - 스냅샷 수정 실패"
    print("✅test_blk024_snapshot_patch - 스냅샷 수정 성공")


def test_blk025_snapshot_delete(create_snapshot,delete_request,wait,get_list):
    snapshot = create_snapshot
    snapshot_id = snapshot["snapshot"]["id"]

    del_snp = delete_request(f"{Endpoints.SNAPSHOT}/{snapshot_id}")

    wait(
        lambda: get_list(
            f"{Endpoints.SNAPSHOT}/{snapshot_id}"
        ).get("status") == "deleted"
    )

    delete_request(f"{Endpoints.BLOCK_STORAGE}/{snapshot_id}")

    assert del_snp["status"] == "deleting", "⛔test_blk025_snapshot_delete - 스냅샷 삭제 실패"
    print("✅test_blk025_snapshot_delete - 스냅샷 삭제 성공")


def test_blk026_scheduler_list(create_snapshot_scheduler,get_list):
    scheduler = create_snapshot_scheduler

    # 조회
    scheduler_list = get_list(Endpoints.SCHEDULER)

    # 검증
    assert len(scheduler_list) > 0, "⛔ 스냅샷 목록이 비어 있음"

    required_fields = ["name", "cron_expression", "max_snapshots","block_storage_id"]
    for snapshots in scheduler_list:
        for field in required_fields:
            assert field in snapshots, "⛔test_blk026_scheduler_list - 스냅샷 목록 조회 실패"
    print("✅test_blk026_scheduler_list - 스냅샷 목록 조회 성공")


def test_blk027_scheduler_list_id(create_snapshot_scheduler,get_list):
    scheduler = create_snapshot_scheduler
    scheduler_id = scheduler["scheduler"]["id"]

    # 조회
    scheduler_list = get_list(f"{Endpoints.SCHEDULER}/{scheduler_id}")

    # 검증
    assert len(scheduler_list) > 0, "⛔ 스냅샷 스케줄러 목록이 비어 있음"
    assert scheduler_list["id"] == scheduler_id,"⛔test_blk027_scheduler_list - 스냅샷 스케줄러 ID 조회 실패"
    print("✅test_blk027_scheduler_list - 스냅샷 스케줄러 ID 조회 성공")


def test_blk029_scheduler_create(create_snapshot_scheduler):
    scheduler = create_snapshot_scheduler
    response_body = scheduler["scheduler"]

    assert "id" in response_body,"⛔test_blk029_scheduler_create - 스냅샷 스케줄러 생성 실패"
    print("✅test_blk029_scheduler_create - 스냅샷 스케줄러 생성 성공")


def test_blk030_scheduler_patch(create_snapshot_scheduler,api_client):
    scheduler = create_snapshot_scheduler
    scheduler_id = scheduler["scheduler"]["id"]

    response = api_client.patch(
        f"{Endpoints.SCHEDULER}/{scheduler_id}",
        json={"name": "team03_patched_scheduler"}
    ).json()

    assert "id" in response,"⛔test_blk030_scheduler_patch - 스냅샷 스케줄러 수정 실패"
    print("✅test_blk030_scheduler_patch - 스냅샷 스케줄러 수정 성공")


def test_blk031_scheduler_delete(create_snapshot_scheduler,delete_request,wait,get_list):
    scheduler = create_snapshot_scheduler
    scheduler_id = scheduler["scheduler"]["id"]

    del_snp = delete_request(f"{Endpoints.SCHEDULER}/{scheduler_id}")

    assert del_snp["status"] == "deleted", "⛔test_blk031_scheduler_delete - 스냅샷 스케줄러 삭제 실패"
    print("✅test_blk031_scheduler_delete - 스냅샷 스케줄러 삭제 성공")


