from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.user import User
from app.models.calculation import Calculation
from app.auth.dependencies import get_current_user
from app.schemas.report import UsageReport


router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/usage", response_model=UsageReport)
def usage_report(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate usage statistics from the current user history."""
    # Include operations that have not been used yet.
    operations = {
        "addition": 0,
        "subtraction": 0,
        "multiplication": 0,
        "division": 0,
        "exponentiation": 0,
        "modulus": 0
    }

    # Count saved calculations by operation for this user only.
    rows = db.query(
        Calculation.operation,
        func.count(Calculation.id)
    ).filter(
        Calculation.user_id == current_user.id
    ).group_by(Calculation.operation).all()

    for operation, count in rows:
        operations[operation] = count

    # Return no most-used operation when the history is empty.
    total = sum(operations.values())
    most_used = max(operations, key=operations.get) if total else None

    return UsageReport(
        total_calculations=total,
        operations=operations,
        most_used_operation=most_used
    )
