import contextlib
import re
from collections.abc import AsyncGenerator
from typing import Any

from playwright.async_api import Page

from tests.infra.cart_page import CartPage
from tests.infra.utils import wait_for_url_to_change
from tests.infra.item_page import ItemPage
from tests.infra.page_object import ReturningElement


class Dashboard:
    def __init__(self, page: Page):
        self.page = page
        self.search_btn = page.get_by_role("button", name="Search")
        self.cart = ReturningElement(page, ".gh-cart", returns=CartPage(page))
        self.search_box = page.get_by_role(
            "combobox", name=re.compile(r"^search", re.IGNORECASE)
        )

    async def search(self, term: str):
        await self.search_box.fill(term)
        await self.search_btn.click()
        await self.page.wait_for_url("**/sch/**")


class MainSearchPage:
    def __init__(self, page: Page):
        self.page = page
        self.max_price_box = page.get_by_role(
            "textbox", name=re.compile(r"^maximum .*", re.IGNORECASE)
        )
        self.min_price_box = page.get_by_role(
            "textbox", name=re.compile(r"^minimum .*$", re.IGNORECASE)
        )
        self.results_items = page.locator(".srp-results .s-card .s-card__link")
        self.next_page_button = page.get_by_label("Go to next search page")

    async def set_min_max_price(self, minimum: float, maximum: float):
        await self.min_price_box.fill(str(minimum))
        await self.max_price_box.fill(str(maximum))
        await wait_for_url_to_change(self.page)

    @contextlib.asynccontextmanager
    async def open_searched_item(self, num: int) -> AsyncGenerator[ItemPage, Any]:
        async with self.page.context.expect_page() as item_page:
            await self.results_items.nth(num).click()

        new_page = await item_page.value
        await new_page.wait_for_load_state()
        yield ItemPage(new_page)
        await new_page.close()

    async def add_multiple_items(self, count: int) -> list[int]:
        prices_list = []
        locator_count = await self.results_items.count()
        count = min(locator_count, count)
        for i in range(count):
            async with self.open_searched_item(i) as item_page:
                prices_list.append(item_page.price)
                await item_page.add_to_cart.click()
        return prices_list
