import pytest
from playwright.sync_api import expect

from tests.e2e.test_calculator import (
    calculator_page,
    perform_calculation
)


def expect_operation_count(page, operation, count):
    row = page.locator("#operation-statistics tr").filter(
        has_text=operation
    )

    expect(row.locator("td").nth(1)).to_have_text(str(count))


@pytest.mark.e2e
def test_empty_usage_statistics(calculator_page):
    page = calculator_page

    expect(page.locator("#total-calculations")).to_have_text("0")

    expect(page.locator("#most-used-operation")).to_have_text(
        "None"
    )

    expect(
        page.locator("#operation-statistics tr")
    ).to_have_count(6)

    for operation in [
        "addition",
        "subtraction",
        "multiplication",
        "division",
        "exponentiation",
        "modulus"
    ]:
        expect_operation_count(page, operation, 0)


@pytest.mark.e2e
def test_usage_statistics_after_calculations(calculator_page):
    page = calculator_page

    perform_calculation(page, "addition", 10, 5)
    expect(page.locator("#total-calculations")).to_have_text("1")

    perform_calculation(page, "addition", 20, 5)
    expect(page.locator("#total-calculations")).to_have_text("2")

    perform_calculation(page, "multiplication", 4, 5)
    expect(page.locator("#total-calculations")).to_have_text("3")

    expect(page.locator("#most-used-operation")).to_have_text(
        "addition"
    )

    expect_operation_count(page, "addition", 2)
    expect_operation_count(page, "multiplication", 1)


@pytest.mark.e2e
def test_statistics_after_edit(calculator_page):
    page = calculator_page

    perform_calculation(page, "addition", 10, 5)

    expect(page.locator("#total-calculations")).to_have_text("1")

    page.get_by_role("button", name="Edit", exact=True).click()

    expect(page.locator("#calculate-button")).to_have_text(
        "Update Calculation"
    )

    perform_calculation(page, "exponentiation", 2, 5)

    expect(page.locator("#most-used-operation")).to_have_text(
        "exponentiation"
    )

    expect(page.locator("#total-calculations")).to_have_text("1")

    expect_operation_count(page, "addition", 0)
    expect_operation_count(page, "exponentiation", 1)


@pytest.mark.e2e
def test_statistics_after_delete(calculator_page):
    page = calculator_page

    perform_calculation(page, "modulus", 17, 5)

    expect(page.locator("#total-calculations")).to_have_text("1")

    page.once("dialog", lambda dialog: dialog.accept())

    page.get_by_role("button", name="Delete", exact=True).click()

    expect(page.locator("#history-message")).to_have_text(
        "Calculation deleted successfully."
    )

    expect(page.locator("#total-calculations")).to_have_text("0")

    expect(page.locator("#most-used-operation")).to_have_text(
        "None"
    )

    expect_operation_count(page, "modulus", 0)


@pytest.mark.e2e
def test_statistics_persistence(calculator_page):
    page = calculator_page

    perform_calculation(page, "division", 20, 4)

    expect(page.locator("#total-calculations")).to_have_text("1")

    page.reload()

    expect(page.locator("#dashboard")).to_be_visible()

    expect(page.locator("#total-calculations")).to_have_text("1")

    expect(page.locator("#most-used-operation")).to_have_text(
        "division"
    )

    expect_operation_count(page, "division", 1)
