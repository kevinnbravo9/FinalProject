import pytest
from playwright.sync_api import expect


@pytest.mark.e2e
def test_home_page(page, app_url):
    page.goto(app_url)

    expect(
        page.get_by_role(
            "heading",
            name="Welcome to the Calculator"
        )
    ).to_be_visible()

    expect(
        page.get_by_role("link", name="Register", exact=True)
    ).to_be_visible()

    expect(
        page.get_by_role("link", name="Login", exact=True)
    ).to_be_visible()
