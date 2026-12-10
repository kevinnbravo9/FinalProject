import pytest
from playwright.sync_api import expect


def register_user(page, app_url):
    page.goto(f"{app_url}/register")

    page.locator("#username").fill("testuser")
    page.locator("#email").fill("test@example.com")
    page.locator("#password").fill("TestPassword123")
    page.locator("#confirm-password").fill("TestPassword123")

    page.get_by_role("button", name="Register").click()

    expect(page).to_have_url(f"{app_url}/login")


def login_user(
    page,
    app_url,
    username="testuser",
    password="TestPassword123"
):
    page.goto(f"{app_url}/login")

    page.locator("#username").fill(username)
    page.locator("#password").fill(password)

    page.get_by_role("button", name="Login").click()


@pytest.mark.e2e
def test_successful_login(page, app_url):
    register_user(page, app_url)
    login_user(page, app_url)

    expect(page).to_have_url(f"{app_url}/dashboard")
    expect(page.locator("#dashboard")).to_be_visible()

    expect(page.locator("#welcome")).to_contain_text(
        "testuser"
    )

    assert page.evaluate(
        "sessionStorage.getItem('access_token')"
    )


@pytest.mark.e2e
def test_incorrect_password(page, app_url):
    register_user(page, app_url)

    login_user(
        page,
        app_url,
        password="WrongPassword123"
    )

    expect(page.locator("#message")).to_have_text(
        "Incorrect username or password"
    )

    expect(page).to_have_url(f"{app_url}/login")


@pytest.mark.e2e
def test_unknown_username(page, app_url):
    login_user(
        page,
        app_url,
        username="unknownuser"
    )

    expect(page.locator("#message")).to_have_text(
        "Incorrect username or password"
    )

    expect(page).to_have_url(f"{app_url}/login")


@pytest.mark.e2e
def test_dashboard_requires_login(page, app_url):
    page.goto(f"{app_url}/dashboard")

    expect(page).to_have_url(f"{app_url}/login")

    assert page.evaluate(
        "sessionStorage.getItem('access_token')"
    ) is None


@pytest.mark.e2e
def test_successful_logout(page, app_url):
    register_user(page, app_url)
    login_user(page, app_url)

    expect(page.locator("#dashboard")).to_be_visible()

    page.locator("#logout-button").click()

    expect(page).to_have_url(f"{app_url}/login")

    assert page.evaluate(
        "sessionStorage.getItem('access_token')"
    ) is None

    page.goto(f"{app_url}/dashboard")

    expect(page).to_have_url(f"{app_url}/login")


@pytest.mark.e2e
def test_back_button_after_logout(page, app_url):
    register_user(page, app_url)
    login_user(page, app_url)

    expect(page.locator("#dashboard")).to_be_visible()

    page.locator("#logout-button").click()

    expect(page).to_have_url(f"{app_url}/login")

    page.go_back()

    expect(page.locator("#dashboard")).not_to_be_visible()

    assert page.evaluate(
        "sessionStorage.getItem('access_token')"
    ) is None
