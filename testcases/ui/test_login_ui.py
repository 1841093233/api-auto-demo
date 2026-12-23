from ui.pages.login_page import LoginPage
from ui.pages.inventory_page import InventoryPage


def test_login_success(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    page.wait_for_url("**/inventory.html")
    inventory = InventoryPage(page)
    assert inventory.get_title() == "Products"


def test_login_wrong_password(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "wrong_password")
    assert "Username and password do not match" in login_page.get_error()


def test_login_empty_username(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("", "secret_sauce")
    assert "Username is required" in login_page.get_error()


def test_login_locked_user(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    assert "Sorry, this user has been locked out" in login_page.get_error()