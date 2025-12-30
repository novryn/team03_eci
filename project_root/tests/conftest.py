import pytest
import os
import requests
from dotenv import load_dotenv
from src.utils.api_client import APIClient
from src.utils.exceptions import TokenNotProvidedError

load_dotenv()


@pytest.fixture(scope="session")
def api_client():
    token = os.getenv("ECI_ACCESS_TOKEN")
    if not token:
        raise TokenNotProvidedError("ECI_ACCESS_TOKEN 없음")

    return APIClient(token)


@pytest.fixture
def unauthorized_client():
    """토큰 없이 요청하기 위한 requests 세션"""
    return requests.Session()
