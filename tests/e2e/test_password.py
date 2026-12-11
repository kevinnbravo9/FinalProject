import pytest
from playwright.sync_api import expect

from tests.e2e.test_calculator import calculator_page
from tests.e2e.test_authentication import login_user


def change_password(page, current, new, confirm):
    page.locator("#current-password").fill(current)
    page.locator("#new-password").fill(new)
    page.locator("#confirm-new-password").fill(confirm)

    page.get_by_role(
        "button", name="Change Password", exact=True
    ).click()


@pytest.mark.e2e
def test_successful_password_change(calculator_page, app_url):
    page = calculator_page

    old_token = page.evaluate(
        "sessionStorage.getItem('access_token')"
    )

    page.once("dialog", lambda dialog: dialog.accept())

    change_password(
        page,
        "TestPassword123",
        "NewPassword123",
        "NewPassword123"
    )

    expect(page).to_have_url(f"{app_url}/login")

    assert page.evaluate(
        "sessionStorage.getItem('access_token')"
    ) is None

    response = page.request.get(
        f"{app_url}/users/me",
        headers={"Authorization": f"Bearer {old_token}"}
    )

    assert response.status == 401

    login_user(page, app_url)

    expect(page.locator("#message")).to_have_text(
        "Incorrect username or password"
    )

    login_user(
        page,
        app_url,
        password="NewPassword123"
    )

    expect(page.locator("#dashboard")).to_be_visible()


@pytest.mark.e2e
def test_incorrect_current_password(calculator_page):
    page = calculator_page

    change_password(
        page,
        "WrongPassword123",
        "NewPassword123",
        "NewPassword123"
    )

    expect(page.locator("#password-message")).to_have_text(
        "Current password is incorrect"
    )

    expect(page.locator("#dashboard")).to_be_visible()


@pytest.mark.e2e
def test_password_confirmation_mismatch(calculator_page):
    page = calculator_page

    change_password(
        page,
        "TestPassword123",
        "NewPassword123",
        "DifferentPassword123"
    )

    expect(page.locator("#password-message")).to_have_text(
        "Passwords do not match."
    )

    expect(page.locator("#dashboard")).to_be_visible()


@pytest.mark.e2e
def test_same_password(calculator_page):
    page = calculator_page

    change_password(
        page,
        "TestPassword123",
        "TestPassword123",
        "TestPassword123"
    )

    expect(page.locator("#password-message")).to_have_text(
        "New password must be different."
    )


@pytest.mark.e2e
def test_short_new_password(calculator_page):
    page = calculator_page

    change_password(
        page,
        "TestPassword123",
        "short",
        "short"
    )

    assert page.locator("#new-password").evaluate(
        "(element) => element.validity.tooShort"
    )

    expect(page.locator("#dashboard")).to_be_visible()


@pytest.mark.e2e
def test_missing_current_password(calculator_page):
    page = calculator_page

    change_password(
        page,
        "",
        "NewPassword123",
        "NewPassword123"
    )

    assert page.locator("#current-password").evaluate(
        "(element) => element.validity.valueMissing"
    )

    expect(page.locator("#dashboard")).to_be_visible()
