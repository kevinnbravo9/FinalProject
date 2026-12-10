import pytest

from app.operations.calculator import calculate


@pytest.mark.parametrize(
    "operation, operands, expected",
    [
        ("addition", [10, 5], 15),
        ("subtraction", [20, 8], 12),
        ("multiplication", [6, 7], 42),
        ("division", [20, 4], 5),
        ("exponentiation", [2, 5], 32),
        ("modulus", [17, 5], 2),
    ]
)
def test_basic_operations(operation, operands, expected):
    assert calculate(operation, operands) == expected


@pytest.mark.parametrize(
    "operation, operands, expected",
    [
        ("addition", [-5, -3], -8),
        ("addition", [0, 0], 0),
        ("subtraction", [3, 10], -7),
        ("multiplication", [-4, 5], -20),
        ("multiplication", [10, 0], 0),
        ("division", [-20, 4], -5),
        ("division", [0, 5], 0),
        ("exponentiation", [5, 0], 1),
        ("exponentiation", [2, -2], 0.25),
        ("exponentiation", [-2, 3], -8),
        ("modulus", [10, 5], 0),
        ("modulus", [-7, 3], 2),
    ]
)
def test_edge_cases(operation, operands, expected):
    assert calculate(operation, operands) == expected


@pytest.mark.parametrize(
    "operation, operands, expected",
    [
        ("addition", [0.1, 0.2], 0.3),
        ("subtraction", [5.5, 2.2], 3.3),
        ("multiplication", [2.5, 4.2], 10.5),
        ("division", [7.5, 2.5], 3),
        ("exponentiation", [9, 0.5], 3),
        ("modulus", [5.5, 2], 1.5),
    ]
)
def test_decimal_operations(operation, operands, expected):
    assert calculate(operation, operands) == pytest.approx(expected)


@pytest.mark.parametrize(
    "operation, operands, error_message",
    [
        ("division", [10, 0], "Cannot divide by zero"),
        ("modulus", [10, 0], "Cannot calculate modulus by zero"),
        ("invalid", [2, 3], "Invalid operation"),
        ("addition", [], "Exactly two operands are required"),
        ("addition", [5], "Exactly two operands are required"),
        ("addition", [1, 2, 3], "Exactly two operands are required"),
        ("addition", [float("inf"), 2], "Operands must be finite numbers"),
        ("addition", [2, float("nan")], "Operands must be finite numbers"),
        ("exponentiation", [0, -1], "Invalid exponentiation"),
        ("exponentiation", [-4, 0.5], "Invalid calculation result"),
        ("exponentiation", [1e308, 2], "Invalid exponentiation"),
        ("multiplication", [1e308, 1e308], "Invalid calculation result"),
    ]
)
def test_invalid_calculations(operation, operands, error_message):
    with pytest.raises(ValueError, match=error_message):
        calculate(operation, operands)
