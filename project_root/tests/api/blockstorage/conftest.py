import pytest
from src.utils.endpoints import Endpoints
from dotenv import load_dotenv
from tests.auth.token_manager import TokenManager
from src.utils.api_client import APIClient

load_dotenv()

@pytest.fixture(scope="session")
def access_token():
    manager = TokenManager()
    return manager.get_token()

@pytest.fixture(scope="session")
def api_client(access_token):
    return APIClient(access_token)

# 단순조회
@pytest.fixture
def get_list(api_client):
    def _get_list(endpoint, params=None):
        response = api_client.get(endpoint, params=params)
        assert response.status_code == 200, "⛔ 상태코드 에러"
        return response.json()
    return _get_list

# 블록스토리지 생성
@pytest.fixture
def create_block_storage(api_client,delete_request):
    created_ids = []

    def _create(payload):
        response = api_client.post(
            Endpoints.BLOCK_STORAGE,
            json=payload
        )
        assert response.status_code == 200, "⛔ 블록스토리지 생성 실패"
        data = response.json()
        created_ids.append(data["id"])
        return data

    yield _create

    # 테스트 종료 후 생성한 리소스 자동 삭제
    for storage_id in created_ids:
        resp = api_client.get(f"{Endpoints.BLOCK_STORAGE}/{storage_id}")
        if resp.status_code == 200:
            delete_request(f"{Endpoints.BLOCK_STORAGE}/{storage_id}")


# 대기
import time

@pytest.fixture
def wait():
    DEFAULT_TIMEOUT = 60
    DEFAULT_INTERVAL = 3

    def _wait(condition):
        start_time = time.time()

        while time.time() - start_time < DEFAULT_TIMEOUT:
            try:
                if condition():
                    return True
            except Exception:
                pass

            time.sleep(DEFAULT_INTERVAL)

        pytest.fail(
            f"⛔ condition not met within {DEFAULT_TIMEOUT}s"
        )

    return _wait


# 블록스토리지 Patch
@pytest.fixture
def patch_block_storage(api_client):
    def _patch(storage_id, attached_machine_id):
        payload = {"attached_machine_id": attached_machine_id}
        response = api_client.patch(
            f"{Endpoints.BLOCK_STORAGE}/{storage_id}",
            json=payload
        )

        # 200 검증
        assert response.status_code == 200, f"⛔ PATCH 실패: {response.status_code}"
        body = response.json()
        assert body.get("id") == storage_id, "⛔ PATCH 응답 ID 불일치"

        return body
    return _patch

# 단순 삭제
@pytest.fixture
def delete_request(api_client):
    def _delete(endpoint: str):
        response = api_client.delete(endpoint)
        return response.json()
    return _delete

# 스냅샷 생성 & 제거
@pytest.fixture
def create_snapshot(api_client, create_block_storage, wait, delete_request, get_list):
    # 1. 블록스토리지 생성
    storage_payload = {
        "name": "team03_for_snapshot",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }

    storage = create_block_storage(storage_payload)
    storage_id = storage["id"]

    wait(
        lambda: api_client.get(
            f"{Endpoints.BLOCK_STORAGE}/{storage_id}"
        ).json()["status"] == "prepared"
    )

    # 2. 스냅샷 생성
    snapshot_payload = {
        "name": "team03_snapshot",
        "block_storage_id": storage_id,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    }

    response = api_client.post(
        Endpoints.SNAPSHOT,
        json=snapshot_payload
    )
    assert response.status_code == 200

    snapshot = {
        "snapshot": response.json(),
        "block_storage_id": storage_id
    }

    # return
    yield snapshot

    # 리소스 정리
    snapshot_id = snapshot["snapshot"]["id"]
    resp = api_client.get(f"{Endpoints.SNAPSHOT}/{snapshot_id}")
    if resp.status_code == 200:
        delete_request(f"{Endpoints.SNAPSHOT}/{snapshot_id}")
        
        wait(
            lambda: get_list(
                f"{Endpoints.SNAPSHOT}/{snapshot_id}"
            ).get("status") == "deleted"
        )

        delete_request(f"{Endpoints.BLOCK_STORAGE}/{storage_id}")


@pytest.fixture
def create_snapshot_scheduler(api_client, create_block_storage, wait, delete_request, get_list):
    storage_payload = {
        "name": "team03_for_scheduler",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }

    storage = create_block_storage(storage_payload)
    storage_id = storage["id"]

    wait(
        lambda: api_client.get(
            f"{Endpoints.BLOCK_STORAGE}/{storage_id}"
        ).json()["status"] == "prepared"
    )

    scheduler_payload = {
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name": "team03_snapshot_scheduler",
        "block_storage_id": storage_id,
        "cron_expression": "2 4 * * *",
        "max_snapshots": 7
    }

    response = api_client.post(
        Endpoints.SCHEDULER,
        json=scheduler_payload
    )
    assert response.status_code == 200

    scheduler = {
        "scheduler": response.json(),
        "block_storage_id": storage_id
    }

    yield scheduler

    scheduler_id = scheduler["scheduler"]["id"]
    resp = api_client.get(f"{Endpoints.SCHEDULER}/{scheduler_id}")

    if resp.status_code == 200:
        delete_request(f"{Endpoints.SCHEDULER}/{scheduler_id}")
        wait(
            lambda: get_list(
                f"{Endpoints.SCHEDULER}/{scheduler_id}"
            ).get("status") == "deleted"
        )
        delete_request(f"{Endpoints.BLOCK_STORAGE}/{storage_id}")
   