from src.services.accountnumber.strategies.rule_based_match_strategy import (
    RuleBasedAccountMatcher,
)
from account_test_cases import test_cases


count = 0

for case in test_cases:
    if case[2] == RuleBasedAccountMatcher.match(case[0], case[1])[1]:
        count += 1
    else:
        print(case)

print(f"Total Test cases: {len(test_cases)}")
print(f"Passed Test cases: {count}")
