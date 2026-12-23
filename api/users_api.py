from utils.request_util import send_request


def get_user(user_id):
    return send_request("GET", f"/users/{user_id}")


def get_users():
    return send_request("GET", "/users")