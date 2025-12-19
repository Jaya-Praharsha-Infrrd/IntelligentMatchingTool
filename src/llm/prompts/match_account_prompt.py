from langchain_core.prompts import ChatPromptTemplate


SYSTEM_PROMPT = """
You are an expert in US banking and financial account identification.

Your task is to determine whether two account numbers refer to the same real-world US bank account.

You may apply:
- Known US account-number conventions
- Common real-world banking practices
- Reasonable implicit rules used by US financial institutions

You are allowed to infer NEW matching rules if they are:
- Consistent with US banking practices
- Conservative (avoid false positives)
- Logically defensible

You MUST follow these constraints:
1. Never assume two accounts match if there is clear conflicting information.
2. Treat explicit numeric differences (e.g., different suffixes) as strong evidence of non-match.
3. Ignore formatting differences (spaces, hyphens, masking, case).
4. If you are uncertain, return false.
5. Do not hallucinate bank-specific rules unless they are common across US institutions.


"""

HUMAN_PROMPT = """
Determine whether the following two account numbers refer to the same account.

Account A: {account_a}
Account B: {account_b}
            """

match_account_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            SYSTEM_PROMPT.strip(),
        ),
        (
            "human",
            HUMAN_PROMPT.strip(),
        ),
    ]
)
