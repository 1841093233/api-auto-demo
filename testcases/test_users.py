from api.users_api import get_user, get_users


def test_get_user_success():
    response = get_user(1)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "email" in data


def test_get_users_list():
    response = get_users()
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_user_with_fixture_param(user_id):
    response = get_user(user_id)
    assert response.status_code == 200
    assert response.json()["id"] == user_id