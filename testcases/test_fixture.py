from api.posts_api import get_post


def test_use_created_post(created_post):
    """用 fixture 提供的文章 id 查询，验证能查到"""
    response = get_post(created_post)
    assert response.status_code == 200
    assert response.json()["id"] == created_post


def test_created_post_title(created_post):
    """验证 fixture 提供的文章存在且有 title"""
    response = get_post(created_post)
    data = response.json()
    assert "title" in data
    assert data["title"]