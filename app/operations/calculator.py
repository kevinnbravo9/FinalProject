import math


def calculate(operation: str, operands: list[float]) -> float:
    """Perform a mathematical operation using two finite operands."""
    if len(operands) != 2:
        raise ValueError("Exactly two operands are required")

    a, b = operands

    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Operands must be finite numbers")

    if operation == "addition":
        result = a + b

    elif operation == "subtraction":
        result = a - b

    elif operation == "multiplication":
        result = a * b

    elif operation == "division":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b

    # Handle exponentiation errors before returning a result.
    elif operation == "exponentiation":
        try:
            result = a ** b
        except (OverflowError, ZeroDivisionError):
            raise ValueError("Invalid exponentiation")

    elif operation == "modulus":
        if b == 0:
            raise ValueError("Cannot calculate modulus by zero")
        result = a % b

    else:
        raise ValueError("Invalid operation")

    # Only real, finite results can be saved by the calculator.
    if isinstance(result, complex) or not math.isfinite(result):
        raise ValueError("Invalid calculation result")

    return result
