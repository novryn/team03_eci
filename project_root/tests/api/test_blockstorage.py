import requests

BASE_URL = "https://portal.gov.elice.cloud/api"

def test_BLK001_block_storage_list(access_token):
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }

    response = requests.get(
        f"{BASE_URL}/user/resource/storage/block_storage",
        headers=headers,
        params={
            "skip": 0,
            "count": 20
        }
    )
    assert response.status_code == 200
    storages = response.json()
    assert len(storages) > 0, "⛔ 생성된 블록 스토리지가 없음"

    required_fields = ["id", "name", "size_gib", "status"]

    for storage in storages:
        for field in required_fields:
            assert field in storage, f"⛔test_BLK001_block_storage_list - 목록 조회 실패"
    print("✅test_BLK001_block_storage_list - 목록 조회 성공")


def test_BLK004_block_storage_list_id(access_token):
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }
    response = requests.get(
        f"{BASE_URL}/user/resource/storage/block_storage/snapshot",
        headers=headers,
        params={
            "id" : "09347a72-fef2-41e0-a3f1-2ccd33f7ba3e",
            "skip": 0,
            "count": 20
        }
    )

    assert response.status_code == 200

    storages = response.json()
    assert len(storages) > 0, "⛔ 생성된 블록 스토리지가 없음"

    required_fields = ["id", "name", "size_gib", "status"]

    for storage in storages:
        for field in required_fields:
            assert field in storage, f"⛔test_BLK004_block_storage_list_id - ID 조회 실패"
    print("✅test_BLK004_block_storage_list_id - ID 조회 성공")


def test_BLK005_create_nondisk(access_token):
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }
    payload = {
        "name": "team3_post",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    response = requests.post(
        f"{BASE_URL}/user/resource/storage/block_storage",
        headers=headers,
        json=payload
    )

    assert response.status_code == 200

    storage_response = response.json()

    assert "id" in storage_response, "⛔ 빈 디스크 블록스토리지 생성 실패"
    print("✅ test_BLK005_create_nondisk - 빈 디스크 블록스토리지 생성 성공")
