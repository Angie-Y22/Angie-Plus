import pytest
from pathlib import Path

@pytest.fixture(scope="session")
def project_root():
    return Path(__file__).resolve().parent.parent

@pytest.fixture(scope="function")
def sample_payload():
    return {"name": "demo", "value": 1}

