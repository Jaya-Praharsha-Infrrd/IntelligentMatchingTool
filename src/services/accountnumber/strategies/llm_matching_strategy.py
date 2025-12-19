from typing import cast

from src.llm.prompts.match_account_prompt import match_account_prompt

from src.llm.client import get_llm
from src.llm.schemas.match_account_schema import AccountMatchResult, ConfidenceLevel
from src.services.accountnumber.interface import AccountNumberMatchingStrategy


class LLMBasedMatchingStrategy(AccountNumberMatchingStrategy):

    @classmethod
    def match(cls, a: str, b: str) -> AccountMatchResult:
        if not a or not b:
            return AccountMatchResult(
                match=False, confidence=ConfidenceLevel.LOW, reason=" "
            )

        llm = get_llm().with_structured_output(AccountMatchResult)

        chain = match_account_prompt | llm

        result = chain.invoke(
            {
                "account_a": a,
                "account_b": b,
            }
        )

        return cast(AccountMatchResult, result)
