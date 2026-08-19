from playwright.async_api import Page


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.subtotal = page.get_by_test_id("SUBTOTAL")
        self.item_total = page.get_by_test_id("ITEM_TOTAL")
