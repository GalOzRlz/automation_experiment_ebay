from playwright.async_api import Page


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        # total without shipping
        self.subtotal = page.get_by_test_id("SUBTOTAL")

    async def get_price(self) -> float:
        return float(await self.subtotal.inner_text())
