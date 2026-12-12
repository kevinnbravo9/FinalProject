from unittest.mock import Mock

import pytest

from app.models.user import User
from app.operations.reports import usage_report


def generate_report(rows):
    """Generate a report using simulated database results."""
    db = Mock()
    db.query.return_value.filter.return_value.group_by.return_value.all.return_value = rows

    user = User(id=1)

    return usage_report(user, db)


def test_empty_report():
    report = generate_report([])

    assert report.total_calculations == 0
    assert report.most_used_operation is None
    assert report.operations == {
        "addition": 0,
        "subtraction": 0,
        "multiplication": 0,
        "division": 0,
        "exponentiation": 0,
        "modulus": 0
    }


@pytest.mark.parametrize(
    "operation",
    [
        "addition",
        "subtraction",
        "multiplication",
        "division",
        "exponentiation",
        "modulus"
    ]
)
def test_report_single_operation(operation):
    report = generate_report([(operation, 3)])

    assert report.total_calculations == 3
    assert report.operations[operation] == 3
    assert report.most_used_operation == operation
    assert sum(report.operations.values()) == 3


def test_report_multiple_operations():
    report = generate_report([
        ("addition", 5),
        ("division", 2),
        ("exponentiation", 3)
    ])

    assert report.total_calculations == 10
    assert report.most_used_operation == "addition"
    assert report.operations["division"] == 2
    assert report.operations["exponentiation"] == 3
    assert report.operations["modulus"] == 0


def test_report_tied_operations():
    report = generate_report([
        ("multiplication", 4),
        ("addition", 4)
    ])

    assert report.total_calculations == 8
    assert report.most_used_operation == "addition"


def test_report_all_operations():
    report = generate_report([
        ("addition", 1),
        ("subtraction", 2),
        ("multiplication", 3),
        ("division", 4),
        ("exponentiation", 5),
        ("modulus", 6)
    ])

    assert report.total_calculations == 21
    assert report.most_used_operation == "modulus"
    assert len(report.operations) == 6
