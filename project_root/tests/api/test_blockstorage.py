import requests
from src.utils.endpoints import Endpoints

def test_BLK001_block_storage_list(api_client):
    response = api_client.get(
        Endpoints.BLOCK_STORAGE,
        params={
            "skip": 0,
            "count": 20
        }
    )
    assert response.status_code == 200,"⛔test_BLK001_block_storage_list - 상태코드에러"
    storage_response = response.json()
    assert len(storage_response) > 0, "⛔ 생성된 블록 스토리지가 없음"

    required_fields = ["id", "name", "size_gib", "status"]

    for storage in storage_response:
        for field in required_fields:
            assert field in storage, "⛔test_BLK001_block_storage_list - 목록 조회 실패"
    print("✅test_BLK001_block_storage_list - 목록 조회 성공")


def test_BLK004_block_storage_list_id(api_client):
    # 블록스토리지 id 추출
    ids = api_client.get(Endpoints.BLOCK_STORAGE).json()
    id_uuid = ids[0]["id"]

    # 요청
    response = api_client.get(
        f"{Endpoints.BLOCK_STORAGE}/{id_uuid}"
    )
    # 검증
    assert response.status_code == 200,"⛔test_BLK004_block_storage_list_id - 상태코드 에러"

    response_body = response.json()
    assert response_body["id"] == id_uuid,"⛔test_BLK004_block_storage_list_id - ID 조회 실패"
    print(response_body["id"],id_uuid)
    print("✅test_BLK004_block_storage_list_id - ID 조회 성공")


def test_BLK005_create_nondisk(api_client):
    payload = {
        "name": "team3_post_nondisk",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    response = api_client.post(
        Endpoints.BLOCK_STORAGE,
        json=payload
    )

    assert response.status_code == 200,"⛔test_BLK005_create_nondisk - 상태코드 에러"

    storage_response = response.json()

    assert "id" in storage_response, "⛔test_BLK005_create_nondisk - 빈 디스크 블록스토리지 생성 실패"
    print("✅test_BLK005_create_nondisk - 빈 디스크 블록스토리지 생성 성공")


def test_BLK00_create_image(api_client):
    # 실제 사용되고 있는 이미지 UUID 추출
    images = api_client.get(Endpoints.BLOCK_STORAGE).json()
    image_uuid = images[0]["image_id"]

    # post 요청
    payload = {
        "name": "team3_post_image",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": image_uuid,
        "snapshot_id": None
    }
    response = api_client.post(
        Endpoints.BLOCK_STORAGE,
        json=payload
    )

    # 검증
    assert response.status_code == 200,"⛔test_BLK00_create_image - 상태코드 에러"

    storage_response = response.json()

    assert "id" in storage_response, "⛔test_BLK005_create_image - 이미지 블록스토리지 생성 실패"
    print("✅test_BLK005_create_image - 이미지 블록스토리지 생성 성공")


def test_BLK006_create_snapshot(api_client):
    # 스냅샷 UUID 추출
    snapshots = api_client.get(Endpoints.SNAPSHOT).json()
    snapshot_uuid = snapshots[0]["id"]
    print(snapshot_uuid)

    # post 요청
    payload = {
        "name": "team3_post_snapshot",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": snapshot_uuid
    }
    response = api_client.post(
        Endpoints.BLOCK_STORAGE,
        json=payload
    )   

    # 검증
    assert response.status_code == 200,"⛔test_BLK005_create_snapshot - 상태코드 에러"

    response_body = response.json()

    assert "id" in response_body, "⛔test_BLK005_create_snapshot - 스냅샷 블록스토리지 생성 실패"
    print("✅test_BLK005_create_snapshot - 스냅샷 블록스토리지 생성 성공")


