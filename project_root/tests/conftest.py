import pytest
import os
from dotenv import load_dotenv
from tests.auth.token_manager import TokenManager

load_dotenv()

@pytest.fixture(scope="session")
def access_token():
    manager = TokenManager()
    return manager.get_token()
