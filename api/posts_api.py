from utils.request_util import send_request


def get_post(post_id):
    return send_request("GET", f"/posts/{post_id}")


def get_posts():
    return send_request("GET", "/posts")


def create_post(title, body, user_id):
    data = {"title": title, "body": body, "userId": user_id}
    return send_request("POST", "/posts", json=data)


def update_post(post_id, title, body, user_id):
    data = {"id": post_id, "title": title, "body": body, "userId": user_id}
    return send_request("PUT", f"/posts/{post_id}", json=data)


def delete_post(post_id):
    return send_request("DELETE", f"/posts/{post_id}")