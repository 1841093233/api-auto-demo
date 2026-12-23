import pytest
from api.posts_api import get_post, create_post
from data.posts_data import GET_POST_CASES


@pytest.mark.parametrize("post_id, expected_status", [
    (1, 200),
    (2, 200),
    (3, 200),
    (99999, 404),
])
def test_get_post_param(post_id, expected_status):
    response = get_post(post_id)
    assert response.status_code == expected_status


@pytest.mark.parametrize("title, body, user_id", [
    ("标题A", "内容A", 1),
    ("标题B", "内容B", 2),
    ("标题C", "内容C", 3),
])
def test_create_post_param(title, body, user_id):
    response = create_post(title, body, user_id)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == title
    assert data["userId"] == user_id


@pytest.mark.parametrize("post_id, expected_status", GET_POST_CASES)
def test_get_post_from_data(post_id, expected_status):
    response = get_post(post_id)
    assert response.status_code == expected_status