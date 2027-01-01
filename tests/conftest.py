import pytest
from pathlib import Path

@pytest.fixture(scope="session")
def project_root():
    return Path(__file__).resolve().parent.parent

@pytest.fixture(scope="function")
def sample_payload():
    return {"name": "demo", "value": 1}

import logging

logger = logging.getLogger(__name__)

@pytest.fixture
def user_store():
    users = [{"id": 1, "name": "demo"}]
    logger.info("准备测试数据")

    yield users

    logger.info("清理测试数据")
    users.clear()
