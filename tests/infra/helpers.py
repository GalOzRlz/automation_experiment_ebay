import re

from playwright.async_api import Page


# extracts price for both NIS and USD
def extract_price(text: str) -> int:
    match = re.search(r"[\d,]+\.\d{2}", text)
    if not match:
        raise ValueError(f"No price found in: {text}")

    raw = match.group(0)  # e.g., "1,111.36"
    clean = raw.replace(",", "")  # turns to "1111.36"
    return int(clean)


async def wait_for_url_to_change(page: Page):
    current_url = page.url
    await page.wait_for_url(lambda url: url != current_url)
