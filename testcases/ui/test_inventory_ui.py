from playwright.sync_api import expect
from ui.pages.login_page import LoginPage
from ui.pages.inventory_page import InventoryPage
from ui.pages.cart_page import CartPage


def _login(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    page.wait_for_url("**/inventory.html")
    return InventoryPage(page)


def test_inventory_list_loaded(page):
    inventory = _login(page)
    expect(page.locator(".inventory_item")).to_have_count(6)


def test_add_to_cart_badge(page):
    inventory = _login(page)
    inventory.add_backpack_to_cart()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")


def test_cart_has_item(page):
    inventory = _login(page)
    inventory.add_backpack_to_cart()
    inventory.go_to_cart()
    page.wait_for_url("**/cart.html")
    expect(page.locator(".cart_item")).to_have_count(1)