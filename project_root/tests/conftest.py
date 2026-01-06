import os
import pytest
import requests
from dotenv import load_dotenv
from src.utils.api_client import APIClient
from src.utils.exceptions import TokenNotProvidedError

load_dotenv()


def pytest_addoption(parser):
    parser.addoption(
        "--local-parallel",
        action="store_true",
        help="Enable pytest-xdist parallel execution (local only)")
    parser.addoption(
        "--workers",
        action="store",
        default=None,
        help="Number of pytest-xdist workers (e.g. 4, 6)")


def pytest_configure(config):
    enable_parallel = (
        config.getoption("--local-parallel")
        or os.getenv("PYTEST_LOCAL_PARALLEL") == "true")

    workers = (
        config.getoption("--workers")
        or os.getenv("PYTEST_WORKERS"))

    if enable_parallel:
        config.option.dist = "loadscope"
        config.option.numprocesses = workers if workers else "auto"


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