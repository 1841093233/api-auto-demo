from ui.pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.cart_item = ".cart_item"
        self.checkout_btn = "#checkout"

    def get_item_count(self):
        return self.page.locator(self.cart_item).count()

    def click_checkout(self):
        self.click(self.checkout_btn)