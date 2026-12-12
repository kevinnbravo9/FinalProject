from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.calculation import Calculation
from app.auth.dependencies import get_current_user
from app.operations.calculator import calculate
from app.schemas.calculation import (
    CalculationCreate,
    CalculationUpdate,
    CalculationResponse
)


router = APIRouter(
    prefix="/calculations",
    tags=["Calculations"]
)


def find_calculation(calculation_id, user_id, db):
    """Find a calculation belonging to the authenticated user."""
    calculation = db.query(Calculation).filter(
        Calculation.id == calculation_id,
        Calculation.user_id == user_id
    ).first()

    # Do not expose calculations belonging to other users.
    if calculation is None:
        raise HTTPException(
            status_code=404,
            detail="Calculation not found"
        )

    return calculation


def get_result(operation, operands):
    """Convert calculation errors into HTTP responses."""
    try:
        return calculate(operation, operands)
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@router.get("", response_model=list[CalculationResponse])
def browse_calculations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Browse the current user calculation history."""
    return db.query(Calculation).filter(
        Calculation.user_id == current_user.id
    ).order_by(Calculation.id.desc()).all()


@router.get("/{calculation_id}", response_model=CalculationResponse)
def read_calculation(
    calculation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Read one calculation owned by the current user."""
    return find_calculation(
        calculation_id, current_user.id, db
    )


@router.post("", response_model=CalculationResponse, status_code=201)
def add_calculation(
    data: CalculationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    result = get_result(data.operation, data.operands)

    # Associate the new calculation with the authenticated user.
    calculation = Calculation(
        user_id=current_user.id,
        operation=data.operation,
        operands=data.operands,
        result=result
    )

    db.add(calculation)
    db.commit()
    db.refresh(calculation)

    return calculation


@router.put("/{calculation_id}", response_model=CalculationResponse)
def edit_calculation(
    calculation_id: int,
    data: CalculationUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    calculation = find_calculation(
        calculation_id, current_user.id, db
    )

    result = get_result(data.operation, data.operands)

    # Update the record only after the new calculation is valid.
    calculation.operation = data.operation
    calculation.operands = data.operands
    calculation.result = result

    db.commit()
    db.refresh(calculation)

    return calculation


@router.delete("/{calculation_id}", status_code=204)
def delete_calculation(
    calculation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    calculation = find_calculation(
        calculation_id, current_user.id, db
    )

    # Remove the calculation after verifying ownership.
    db.delete(calculation)
    db.commit()

    return Response(status_code=204)
