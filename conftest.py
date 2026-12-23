import pytest
import requests


@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    yield s
    s.close()


@pytest.fixture
def created_post():
    """提供一个已知存在的文章 id。
    jsonplaceholder 的 POST 是模拟写入，不持久化，
    不能拿新建返回的 id 去 GET，否则必然 404。
    """
    yield 1


@pytest.fixture(params=[1, 2, 3])
def user_id(request):
    return request.param