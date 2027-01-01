import pytest
from common.api_client import UserClient


@pytest.mark.api
def test_get_user_by_id():
    client = UserClient()
    user = client.get_user(1)

    assert user["id"] == 1
    assert user["username"] == "Bret"
