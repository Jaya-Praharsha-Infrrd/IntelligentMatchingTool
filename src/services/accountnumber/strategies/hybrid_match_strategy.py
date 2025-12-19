from src.services.accountnumber.interface import AccountNumberMatchingStrategy


class HybridAccountMatchingStrategy(AccountNumberMatchingStrategy):
    @classmethod
    def match(
        cls,
        a: str,
        b: str,
    ):
        pass
