import requests

def test_BLK001_BlockListCheck(driver,login):
    response = requests.get(
        "https://api.example.com/user/resource/storage/block_storage",
        headers={
            "Host": "portal.gov.elice.cloud",
            "Authorization": "Bearer VALID_ACCESS_TOKEN",
            "Content-Type": "application/json"
        },
        params={"skip": 0, "count": 20}
    )

    assert response.status_code == 200

    storages = response.json()
    assert len(storages) > 0, "⛔생성된 블록스토리지가 없음"

    required_fields = ["id", "name", "size_gb", "status"]

    for storage in storages:
        for field in required_fields:
            assert field in storage,"⛔[FAIL] test_BLK001_BlockListCheck - 목록 조회 실패"
    print("✅test_BLK001_BlockListCheck - 목록 조회 성공")


    