import pytest
from playwright.sync_api import expect

from tests.e2e.test_calculator import (
    calculator_page,
    perform_calculation
)


@pytest.fixture
def saved_calculation(calculator_page):
    page = calculator_page

    perform_calculation(page, "addition", 10, 5)

    expect(
        page.locator("#calculation-history tr")
    ).to_have_count(1)

    expect(page.locator("#total-calculations")).to_have_text("1")

    return page


@pytest.mark.e2e
def test_browse_calculations(saved_calculation):
    page = saved_calculation

    perform_calculation(page, "multiplication", 4, 5)

    rows = page.locator("#calculation-history tr")

    expect(rows).to_have_count(2)
    expect(rows.first).to_contain_text("multiplication")
    expect(rows.last).to_contain_text("addition")


@pytest.mark.e2e
def test_read_calculation(saved_calculation):
    page = saved_calculation

    page.get_by_role("button", name="View", exact=True).click()

    details = page.locator("#calculation-details")

    expect(details).to_contain_text("Operation: addition")
    expect(details).to_contain_text("Operands: 10, 5")
    expect(details).to_contain_text("Result: 15")


@pytest.mark.e2e
def test_edit_calculation(saved_calculation):
    page = saved_calculation

    page.get_by_role("button", name="Edit", exact=True).click()

    expect(page.locator("#operand1")).to_have_value("10")
    expect(page.locator("#operand2")).to_have_value("5")

    expect(page.locator("#calculate-button")).to_have_text(
        "Update Calculation"
    )

    perform_calculation(page, "multiplication", 6, 5)

    expect(page.locator("#result")).to_have_text("Result: 30")

    expect(page.locator("#calculation-message")).to_have_text(
        "Calculation updated successfully."
    )

    rows = page.locator("#calculation-history tr")

    expect(rows).to_have_count(1)
    expect(rows.first).to_contain_text("multiplication")
    expect(rows.first.locator("td").nth(3)).to_have_text("30")


@pytest.mark.e2e
def test_cancel_edit(saved_calculation):
    page = saved_calculation

    page.get_by_role("button", name="Edit", exact=True).click()

    expect(page.locator("#cancel-edit")).to_be_visible()

    page.locator("#operand1").fill("100")
    page.locator("#cancel-edit").click()

    expect(page.locator("#calculate-button")).to_have_text(
        "Calculate"
    )

    expect(page.locator("#cancel-edit")).to_be_hidden()

    expect(
        page.locator("#calculation-history tr td").nth(3)
    ).to_have_text("15")


@pytest.mark.e2e
def test_delete_calculation(saved_calculation):
    page = saved_calculation

    page.once("dialog", lambda dialog: dialog.accept())

    page.get_by_role("button", name="Delete", exact=True).click()

    expect(page.locator("#history-message")).to_have_text(
        "Calculation deleted successfully."
    )

    expect(
        page.locator("#calculation-history tr")
    ).to_have_count(0)

    expect(page.locator("#total-calculations")).to_have_text("0")


@pytest.mark.e2e
def test_cancel_delete(saved_calculation):
    page = saved_calculation

    page.once("dialog", lambda dialog: dialog.dismiss())

    page.get_by_role("button", name="Delete", exact=True).click()

    expect(
        page.locator("#calculation-history tr")
    ).to_have_count(1)

    expect(page.locator("#total-calculations")).to_have_text("1")


@pytest.mark.e2e
def test_calculation_persistence(saved_calculation):
    page = saved_calculation

    page.reload()

    expect(page.locator("#dashboard")).to_be_visible()

    rows = page.locator("#calculation-history tr")

    expect(rows).to_have_count(1)
    expect(rows.first).to_contain_text("addition")
    expect(rows.first.locator("td").nth(3)).to_have_text("15")
