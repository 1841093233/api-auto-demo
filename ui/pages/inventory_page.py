from ui.pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.title = ".title"
        self.add_backpack_btn = "[data-test='add-to-cart-sauce-labs-backpack']"
        self.cart_link = ".shopping_cart_link"
        self.cart_badge = ".shopping_cart_badge"
        self.items = ".inventory_item"

    def get_title(self):
        return self.get_text(self.title)

    def add_backpack_to_cart(self):
        self.click(self.add_backpack_btn)

    def go_to_cart(self):
        self.click(self.cart_link)

    def get_cart_count(self):
        return self.page.locator(self.cart_badge).inner_text()

    def get_item_count(self):
        return self.page.locator(self.items).count()