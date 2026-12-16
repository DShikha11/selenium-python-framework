import threading

import pytest
from selenium import webdriver

from app import create_server
from quote_page import QuotePage


@pytest.fixture(scope="session")
def url():
    server = create_server()
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(scope="session")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def page(driver):
    return QuotePage(driver)


def test_wrong_password_is_refused(page, url):
    page.sign_in(url, "demo", "wrong")
    page.wait_for_text("login-error", "Wrong username or password")


@pytest.mark.parametrize("age, premium", [(18, "200"), (49, "200"), (50, "300"), (70, "300")])
def test_premium_by_age(page, url, age, premium):
    page.sign_in(url, "demo", "demo-pass")
    page.request_quote("Asha Rao", age, 100_000)
    page.wait_for_text("premium", premium)


@pytest.mark.parametrize("name, age, cover, error", [
    ("Asha Rao", 17, 100_000, "Age must be 18 to 70"),
    ("Asha Rao", 35, 9_999, "Cover must be 10000 to 1000000"),
    (" ", 35, 100_000, "Customer name is required"),
])
def test_invalid_details_are_refused(page, url, name, age, cover, error):
    page.sign_in(url, "demo", "demo-pass")
    page.request_quote(name, age, cover)
    page.wait_for_text("quote-error", error)
