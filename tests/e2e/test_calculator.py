import pytest
from playwright.sync_api import expect

from tests.e2e.test_authentication import register_user, login_user


@pytest.fixture
def calculator_page(page, app_url):
    register_user(page, app_url)
    login_user(page, app_url)

    expect(page.locator("#dashboard")).to_be_visible()

    return page


def perform_calculation(page, operation, first, second):
    page.locator("#operation").select_option(operation)
    page.locator("#operand1").fill(str(first))
    page.locator("#operand2").fill(str(second))

    page.locator("#calculate-button").click()


@pytest.mark.e2e
@pytest.mark.parametrize(
    "operation, first, second, result",
    [
        ("addition", 10, 5, 15),
        ("subtraction", 10, 8, 2),
        ("multiplication", 8, 5, 40),
        ("division", 35, 7, 5),
        ("exponentiation", 2, 5, 32),
        ("modulus", 17, 5, 2),
        ("addition", 2.5, 1.5, 4),
        ("multiplication", -4, 3, -12)
    ]
)
def test_calculator_operations(
    calculator_page, operation, first, second, result
):
    page = calculator_page

    perform_calculation(page, operation, first, second)

    expect(page.locator("#result")).to_have_text(
        f"Result: {result}"
    )

    expect(page.locator("#calculation-message")).to_have_text(
        "Calculation saved successfully."
    )

    expect(
        page.locator("#calculation-history tr")
    ).to_have_count(1)

    expect(
        page.locator("#calculation-history tr td").nth(3)
    ).to_have_text(str(result))

    expect(page.locator("#total-calculations")).to_have_text("1")


@pytest.mark.e2e
@pytest.mark.parametrize("operation", ["division", "modulus"])
def test_zero_divisor(calculator_page, operation):
    page = calculator_page

    perform_calculation(page, operation, 10, 0)

    expect(page.locator("#calculation-message")).to_have_text(
        "The second number cannot be zero."
    )

    expect(page.locator("#result")).to_be_empty()

    expect(
        page.locator("#calculation-history tr")
    ).to_have_count(0)

    expect(page.locator("#total-calculations")).to_have_text("0")


@pytest.mark.e2e
def test_missing_operand(calculator_page):
    page = calculator_page

    page.locator("#operand1").fill("10")
    page.locator("#operand2").fill("")

    page.locator("#calculate-button").click()

    assert page.locator("#operand2").evaluate(
        "(element) => element.validity.valueMissing"
    )

    expect(page.locator("#result")).to_be_empty()

    expect(
        page.locator("#calculation-history tr")
    ).to_have_count(0)
