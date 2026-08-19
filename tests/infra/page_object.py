from typing import Any, Self

from playwright.async_api import Locator, Page


class ReturningElement:
    def __init__(self, page: Page, selector: str, returns=None) -> None:
        self.selector = selector
        self._locator = page.locator(selector)
        self._returns = returns

    @property
    def locator(self) -> Locator:
        return self._locator

    @property
    def returns(self) -> Any:
        return self._returns

    async def click(self) -> Any | Self:
        await self.locator.click()
        return self.returns
