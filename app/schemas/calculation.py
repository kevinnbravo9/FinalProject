from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, FiniteFloat


OperationType = Literal[
    "addition",
    "subtraction",
    "multiplication",
    "division",
    "exponentiation",
    "modulus"
]


class CalculationCreate(BaseModel):
    operation: OperationType
    operands: list[FiniteFloat] = Field(min_length=2, max_length=2)


class CalculationUpdate(CalculationCreate):
    pass


class CalculationResponse(CalculationCreate):
    id: int
    user_id: int
    result: float
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
