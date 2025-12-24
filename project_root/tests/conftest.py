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
def create_block_storage(api_client):
    def _create(payload):
        response = api_client.post(
            Endpoints.BLOCK_STORAGE,
            json=payload
        )
        return response
    return _create
