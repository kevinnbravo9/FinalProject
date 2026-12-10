import pytest
from playwright.sync_api import expect


def fill_registration(
    page,
    username="testuser",
    email="test@example.com",
    password="TestPassword123",
    confirm_password="TestPassword123"
):
    page.locator("#username").fill(username)
    page.locator("#email").fill(email)
    page.locator("#password").fill(password)
    page.locator("#confirm-password").fill(confirm_password)


@pytest.mark.e2e
def test_successful_registration(page, app_url):
    page.goto(f"{app_url}/register")

    fill_registration(page)

    page.get_by_role("button", name="Register").click()

    expect(page).to_have_url(f"{app_url}/login")


@pytest.mark.e2e
def test_duplicate_username(page, app_url):
    page.goto(f"{app_url}/register")

    fill_registration(page)

    page.get_by_role("button", name="Register").click()

    expect(page).to_have_url(f"{app_url}/login")

    page.goto(f"{app_url}/register")

    fill_registration(page, email="another@example.com")

    page.get_by_role("button", name="Register").click()

    expect(page.locator("#message")).to_have_text(
        "Username or email already exists"
    )

    expect(page).to_have_url(f"{app_url}/register")


@pytest.mark.e2e
def test_invalid_email(page, app_url):
    page.goto(f"{app_url}/register")

    fill_registration(page, email="invalid-email")

    page.get_by_role("button", name="Register").click()

    assert page.locator("#email").evaluate(
        "(element) => element.validity.typeMismatch"
    )

    expect(page).to_have_url(f"{app_url}/register")


@pytest.mark.e2e
def test_short_password(page, app_url):
    page.goto(f"{app_url}/register")

    fill_registration(
        page,
        password="short",
        confirm_password="short"
    )

    page.get_by_role("button", name="Register").click()

    assert page.locator("#password").evaluate(
        "(element) => element.validity.tooShort"
    )

    expect(page).to_have_url(f"{app_url}/register")


@pytest.mark.e2e
def test_password_mismatch(page, app_url):
    page.goto(f"{app_url}/register")

    fill_registration(
        page,
        confirm_password="DifferentPassword123"
    )

    page.get_by_role("button", name="Register").click()

    expect(page.locator("#message")).to_have_text(
        "Passwords do not match."
    )

    expect(page).to_have_url(f"{app_url}/register")
