from src.services.accountnumber.interface import AccountNumberMatchingStrategy
from src.llm.prompts.match_account_prompt import match_account_prompt
from src.llm.schemas.match_account_schema import AccountMatchResult, ConfidenceLevel

from src.llm.client import get_llm


class LLMBasedMatchingStrategy(AccountNumberMatchingStrategy):

    @classmethod
    def match(cls, a: str, b: str):
        if not a or not b:
            return AccountMatchResult(
                match=False, confidence=ConfidenceLevel.LOW, reason=None
            )

        llm = get_llm().with_structured_output(AccountMatchResult)

        chain = match_account_prompt | llm

        return chain.invoke(
            {
                "account_a": a,
                "account_b": b,
            }
        )
