import re

from playwright.async_api import Page, expect

from tests.infra.utils import extract_price


class ItemPage:
    def __init__(self, page: Page):
        self.page = page
        self.add_to_cart = page.get_by_test_id("x-atc-action")
        self.overlay = page.locator(
            "div.lightbox-dialog__main, div.vi-overlay-container"
        )
        self.price_item_original = page.get_by_test_id("x-price-primary")
        self.price_item_approx_local = page.get_by_test_id("x-price-approx")

    async def get_title(self):
        await self.page.get_by_test_id("x-item-title").inner_text()

    async def add_item_to_cart(self):
        await self.add_to_cart.click()
        await expect(self.overlay).to_contain_text(
            re.compile("added to cart|item added", re.IGNORECASE), timeout=10000
        )

    @property
    async def price(self) -> int:
        if await self.price_item_approx_local.is_visible():
            price = await self.price_item_approx_local.inner_text()
        else:
            price = await self.price_item_original.inner_text()
        return extract_price(price)
