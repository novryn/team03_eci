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

