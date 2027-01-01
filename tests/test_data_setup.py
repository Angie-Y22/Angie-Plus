import pytest

@pytest.mark.data
def test_user_store_add(user_store):
    user_store.append({"id": 2, "name": "new"})
    assert len(user_store) == 2
