from playwright.sync_api import Page, expect

SITE = "https://www.saucedemo.com/"
CATALOG = f"{SITE}inventory.html"
BASKET = f"{SITE}cart.html"

LOGIN = "standard_user"
PASS = "secret_sauce"
ITEM_NAME = "Sauce Labs Backpack"


def open_session(browser: Page, secret: str) -> None:
browser.goto(SITE)
browser.locator('[data-test="username"]').fill(LOGIN)
browser.locator('[data-test="password"]').fill(secret)
browser.locator('[data-test="login-button"]').click()


def put_item_in_basket(browser: Page) -> None:
expect(browser.locator('[data-test="inventory-container"]')).to_be_visible()

browser.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()

cart_counter = browser.locator('[data-test="shopping-cart-badge"]')
expect(cart_counter).to_have_text("1")


def test_login_form_is_visible(page: Page) -> None:
page.goto(SITE)

login_field = page.locator('[data-test="username"]')
password_field = page.locator('[data-test="password"]')
submit_button = page.locator('[data-test="login-button"]')

expect(login_field).to_be_visible()
expect(password_field).to_be_visible()
expect(submit_button).to_be_visible()


def test_user_can_sign_in(page: Page) -> None:
open_session(page, PASS)

expect(page).to_have_url(CATALOG)
expect(page.locator('[data-test="inventory-container"]')).to_be_visible()


def test_item_can_be_added_to_basket(page: Page) -> None:
open_session(page, PASS)
put_item_in_basket(page)


def test_basket_contains_selected_item(page: Page) -> None:
open_session(page, PASS)
put_item_in_basket(page)

page.locator('[data-test="shopping-cart-link"]').click()

expect(page).to_have_url(BASKET)

basket_content = page.locator('[data-test="cart-list"]')
expect(basket_content).to_be_visible()

selected_item = basket_content.locator('[data-test="inventory-item-name"]')

expect(selected_item).to_have_count(1)
expect(selected_item).to_be_visible()
expect(selected_item).to_have_text(ITEM_NAME)


def test_sign_in_with_wrong_password(page: Page) -> None:
open_session(page, "wrong_password")

alert = page.locator('[data-test="error"]')

expect(alert).to_be_visible()
expect(alert).to_contain_text("Username and password do not match")
expect(page).to_have_url(SITE)