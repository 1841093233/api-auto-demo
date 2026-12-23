import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from config.config import BASE_URL, TIMEOUT
from utils.logger import logger


def _create_session():
    s = requests.Session()
    retry = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=[500, 502, 503, 504],
    )
    adapter = HTTPAdapter(max_retries=retry)
    s.mount("http://", adapter)
    s.mount("https://", adapter)
    return s


_session = _create_session()


def send_request(method, path, **kwargs):
    url = BASE_URL + path
    logger.info(f"请求: {method} {url}")
    if "json" in kwargs:
        logger.info(f"请求体: {kwargs['json']}")

    try:
        response = _session.request(
            method=method,
            url=url,
            timeout=TIMEOUT,
            **kwargs
        )
    except requests.exceptions.RequestException as e:
        logger.error(f"请求异常: {e}")
        raise

    logger.info(f"状态码: {response.status_code}")
    logger.info(f"响应: {response.text[:300]}")
    return response