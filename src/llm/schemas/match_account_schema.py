from enum import Enum
from typing import Optional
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
    reason: Optional[str] = Field(
        default=None, description="Reason for the match. Required if match is true."
    )
