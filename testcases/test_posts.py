from api.posts_api import get_post, create_post


def test_get_post_success():
    response = get_post(1)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data


def test_create_post_success():
    response = create_post("我的标题", "我的内容", 1)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "我的标题"
    assert data["body"] == "我的内容"


def test_get_post_not_exist():
    response = get_post(99999)
    assert response.status_code == 404