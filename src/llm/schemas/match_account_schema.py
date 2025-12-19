from enum import Enum

from pydantic import BaseModel, Field


class ConfidenceLevel(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class AccountMatchResult(BaseModel):
    match: bool = Field(
        description="Whether the two account numbers refer to the same account"
    )
    confidence: ConfidenceLevel = Field(description="Confidence level of the decision")
    reason: str = Field(
        description="Explanation for why the accounts were matched or not matched"
    )
