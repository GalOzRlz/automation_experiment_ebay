from playwright.async_api import Page

from tests.infra.item_page import ItemPage
from tests.infra.main_page import MainSearchPage, Dashboard
import allure

async def attach_screenshot(page: Page, name: str = "screenshot"):
    screenshot = await page.screenshot(full_page=False)
    allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)

async def search_items_by_price(page: Page, query: str, min_price: float, max_price: float, max_items: int ) -> list[str]:
    prices_list_url_list = []
    main_page = MainSearchPage(page)
    dashboard = Dashboard(page)
    await dashboard.search(query)
    await main_page.set_min_max_price(min_price, max_price)
    while len(prices_list_url_list) < max_items:
        for item in await main_page.results_items.all():
            prices_list_url_list.append(item.get_attribute("href"))
        if main_page.next_page_button.is_visible():
            await main_page.next_page_button.click()
        else:
            break
    return prices_list_url_list


async def add_items_by_url(page: Page, urls: list[str]):
     for url in urls:
         await page.goto(url)
         item_page = ItemPage(page)
         await item_page.add_item_to_cart()
         await attach_screenshot(page, name=f"added {await item_page.get_title()}")
         await page.go_back()

async def assert_total_not_exceeded(page, item_count: int, item_price_limit: float):
    sum_limit = item_count * item_price_limit
    cart_page = await Dashboard(page).cart.click()
    await attach_screenshot(page, name="check total")
    assert await cart_page.get_price() <= sum_limit, "total price is above the set limit!"


