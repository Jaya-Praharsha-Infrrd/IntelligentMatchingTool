from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate

examples = [
    {
        "input": "Account A: 123456789012\nAccount B: 123456789012",
        "output": "Match: true\nConfidence: high\nReason: The account numbers are identical after normalization.",
    },
    {
        "input": "Account A: ****1234\nAccount B: 00001234",
        "output": "Match: true\nConfidence: high\nReason: Account A is masked except for the last four digits, which match Account B after normalization.",
    },
    {
        "input": "Account A: 6002520390\nAccount B: 0390",
        "output": "Match: true\nConfidence: high\nReason: Account B matches the last four digits of Account A, which is a common truncation used in bank statements.",
    },
    {
        "input": "Account A: 123456789012\nAccount B: 123456789013",
        "output": "Match: false\nConfidence: high\nReason: The account numbers differ by an explicit digit, which is strong evidence they are not the same account.",
    },
    {
        "input": "Account A: ****1234\nAccount B: 5678",
        "output": "Match: false\nConfidence: high\nReason: The visible digits of the masked account do not match the other account number.",
    },
    {
        "input": "Account A: 3310-20\nAccount B: 0010",
        "output": "Match: false\nConfidence: high\nReason: The base account values differ after normalization, and a suffix does not override a base mismatch.",
    },
]


few_shot_prompt = FewShotChatMessagePromptTemplate(
    examples=examples,
    example_prompt=ChatPromptTemplate.from_messages(
        [("human", "{input}"), ("assistant", "{output}")]
    ),
)
