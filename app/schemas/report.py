from pydantic import BaseModel


class UsageReport(BaseModel):
    total_calculations: int
    operations: dict[str, int]
    most_used_operation: str | None
