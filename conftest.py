from os import environ
from pathlib import Path

import allure
import pytest
import pytest_asyncio
from playwright.async_api import async_playwright


@pytest_asyncio.fixture(scope="session")
async def browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=environ.get("HEADED") == '1')
        yield browser
        await browser.close()

@pytest_asyncio.fixture(scope="function")
async def context(browser):
    ctx = await browser.new_context(
        locale="en-US",
    )
    yield ctx
    await ctx.close()

@pytest_asyncio.fixture(scope="function")
async def open_ebay(page):
    page.goto("https://www.ebay.com/")
    yield page

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_teardown(item, nextitem):
    yield

    if hasattr(item, "rep_call") and item.rep_call.failed:
        artifacts_dir = item.funcargs.get("output_path")
        if not artifacts_dir:
            return

        artifacts_path = Path(artifacts_dir)
        if not artifacts_path.is_dir():
            return

        for file in artifacts_path.iterdir():
            if not file.is_file():
                continue

            if file.suffix == ".png":
                allure.attach.file(
                    str(file),
                    name=f"Screenshot_{file.name}",
                    attachment_type=allure.attachment_type.PNG,
                )
            elif file.suffix == ".webm":
                allure.attach.file(
                    str(file),
                    name=f"Video_{file.name}",
                    attachment_type=allure.attachment_type.WEBM,
                )
            elif file.suffix == ".zip" and "trace" in file.name.lower():
                allure.attach.file(
                    str(file),
                    name=f"Trace_{file.name}",
                    attachment_type="application/vnd.allure.playwright-trace",
                )
