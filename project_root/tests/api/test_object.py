import requests
from src.utils.endpoints import Endpoints


def test_obj001_get_object_storage(api_client):
    response = api_client.get(Endpoints.OBJECT_STORAGE)
    assert response.status_code == 200, (
        "⛔test_obj001_get_object_storage - 조회 실패"
    )


def test_obj002_get_object_storage_unauthorized():
    r = requests.get(Endpoints.OBJECT_STORAGE, allow_redirects=False)

    assert r.status_code in (401, 403, 302, 307), (
        "⛔test_obj002_get_object_storage_unauthorized - 4XX 코드 검증 실패"
    )
    print(r.status_code, r.headers.get("location"), r.headers.get("content-type"))






