import json
from pathlib import Path

import pytest
from playwright.async_api import Page

from tests.utils import (
    add_items_by_url,
    assert_total_not_exceeded,
    search_items_by_price,
)

TEST_DATA_PATH = Path(__file__).parent.resolve() / "data" / "test_data.json"
ITEM_DATA = TEST_DATA_PATH.read_text(encoding="utf-8")
SCENARIOS = json.loads(TEST_DATA_PATH.read_text())["scenarios"]

@pytest.mark.parametrize(
    "query, max_price, items_count",
    [
        pytest.param( s["item_name"], s["max_price"], s["items_count"], id=s["name"])
        for s in SCENARIOS
    ],
)
async def test_e2e_multiple_items_max_price(open_ebay: Page, query: str, max_price:float, items_count: int):
    page = open_ebay
    url_list = await search_items_by_price(page, query=query,  min_price=0, max_price=max_price, max_items=items_count)
    await add_items_by_url(page, url_list)
    await assert_total_not_exceeded(page, items_count, max_price)

