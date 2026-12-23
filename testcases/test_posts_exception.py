from api.posts_api import get_post, create_post, delete_post


def test_get_post_invalid_id():
    response = get_post(99999)
    assert response.status_code == 404


def test_get_post_string_id():
    response = get_post("abc")
    print("返回状态码：", response.status_code)
    assert response.status_code in [400, 404]


def test_create_post_missing_field():
    response = create_post("只有标题", "", 1)
    assert response.status_code == 201


def test_delete_post():
    response = delete_post(1)
    assert response.status_code == 200