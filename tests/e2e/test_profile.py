import pytest
from playwright.sync_api import expect

from tests.e2e.test_calculator import calculator_page
from tests.e2e.test_authentication import login_user


def update_profile(page, username, email):
    page.locator("#profile-username").fill(username)
    page.locator("#profile-email").fill(email)

    page.get_by_role(
        "button", name="Update Profile", exact=True
    ).click()


@pytest.mark.e2e
def test_update_profile(calculator_page):
    page = calculator_page

    update_profile(page, "updateduser", "updated@example.com")

    expect(page.locator("#profile-message")).to_have_text(
        "Profile updated successfully."
    )

    expect(page.locator("#welcome")).to_have_text(
        "Welcome, updateduser"
    )

    expect(page.locator("#user-email")).to_have_text(
        "updated@example.com"
    )

    page.reload()

    expect(page.locator("#dashboard")).to_be_visible()

    expect(page.locator("#profile-username")).to_have_value(
        "updateduser"
    )

    expect(page.locator("#profile-email")).to_have_value(
        "updated@example.com"
    )


@pytest.mark.e2e
def test_login_with_updated_username(calculator_page, app_url):
    page = calculator_page

    update_profile(page, "updateduser", "updated@example.com")

    expect(page.locator("#profile-message")).to_have_text(
        "Profile updated successfully."
    )

    page.locator("#logout-button").click()

    expect(page).to_have_url(f"{app_url}/login")

    login_user(page, app_url)

    expect(page.locator("#message")).to_have_text(
        "Incorrect username or password"
    )

    login_user(page, app_url, username="updateduser")

    expect(page.locator("#dashboard")).to_be_visible()

    expect(page.locator("#welcome")).to_have_text(
        "Welcome, updateduser"
    )


@pytest.mark.e2e
@pytest.mark.parametrize(
    "username, email",
    [
        ("seconduser", "updated@example.com"),
        ("updateduser", "second@example.com")
    ]
)
def test_duplicate_profile(calculator_page, app_url, username, email):
    page = calculator_page

    response = page.request.post(
        f"{app_url}/register",
        data={
            "username": "seconduser",
            "email": "second@example.com",
            "password": "SecondPassword123"
        }
    )

    assert response.status == 201

    update_profile(page, username, email)

    expect(page.locator("#profile-message")).to_have_text(
        "Username or email already exists"
    )

    expect(page.locator("#welcome")).to_have_text(
        "Welcome, testuser"
    )

    page.reload()

    expect(page.locator("#dashboard")).to_be_visible()

    expect(page.locator("#profile-username")).to_have_value(
        "testuser"
    )

    expect(page.locator("#profile-email")).to_have_value(
        "test@example.com"
    )


@pytest.mark.e2e
def test_invalid_profile_email(calculator_page):
    page = calculator_page

    update_profile(page, "testuser", "invalid-email")

    assert page.locator("#profile-email").evaluate(
        "(element) => element.validity.typeMismatch"
    )

    expect(page.locator("#user-email")).to_have_text(
        "test@example.com"
    )


@pytest.mark.e2e
def test_short_profile_username(calculator_page):
    page = calculator_page

    update_profile(page, "ab", "test@example.com")

    assert page.locator("#profile-username").evaluate(
        "(element) => element.validity.tooShort"
    )

    expect(page.locator("#welcome")).to_have_text(
        "Welcome, testuser"
    )
