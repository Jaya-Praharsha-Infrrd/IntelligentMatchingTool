import re
from enum import Enum
from typing import Optional, Tuple


class MatchType(Enum):
    EXACT_MATCH = "exact_match"
    BASE_MATCH = "base_account_match"
    LAST4_MATCH = "last4_match"
    NO_MATCH = "no_match"
    LLM_MATCH = "llm_match"


class RuleBasedAccountMatcher:
    LAST_N = 4
    MAX_SUFFIX_LEN = 2

    @staticmethod
    def _extract_digits(value: Optional[str]) -> str:
        if not value:
            return ""
        return "".join(re.findall(r"\d", value))

    @staticmethod
    def _strip_leading_zeros(value: str) -> str:
        stripped = value.lstrip("0")
        return stripped if stripped else "0"

    @staticmethod
    def _extract_numeric_suffix(value: Optional[str]) -> Optional[str]:
        """
        Extract trailing numeric suffix like '-01' or '-6'
        """
        if not value:
            return None
        match = re.search(r"-(\d+)$", value)
        return match.group(1) if match else None

    @classmethod
    def _extract_base_account(cls, value: str) -> str:
        """
        Ignore ONE short numeric suffix like -01 or -6.
        Do not collapse multiple or complex suffixes.
        """
        if "-" not in value:
            return value

        parts = value.split("-")

        # Formatting only (e.g. 1234-5678-9012)
        if all(part.isdigit() and len(part) > cls.MAX_SUFFIX_LEN for part in parts):
            return "".join(parts)

        # Base + single short suffix
        if (
            len(parts) == 2
            and parts[1].isdigit()
            and len(parts[1]) <= cls.MAX_SUFFIX_LEN
        ):
            return parts[0]

        return value

    @classmethod
    def match(cls, a: Optional[str], b: Optional[str]) -> Tuple[MatchType, bool]:
        """
        Deterministic rule-based matching.
        """
        if not a or not b:
            return MatchType.NO_MATCH, False

        # ---- NEW: suffix guard (authoritative) ----
        a_suffix = cls._extract_numeric_suffix(a)
        b_suffix = cls._extract_numeric_suffix(b)

        if a_suffix and b_suffix and a_suffix != b_suffix:
            return MatchType.NO_MATCH, False

        a_digits = cls._extract_digits(a)
        b_digits = cls._extract_digits(b)

        if not a_digits or not b_digits:
            return MatchType.NO_MATCH, False

        # 1. Exact numeric match
        a_num = cls._strip_leading_zeros(a_digits)
        b_num = cls._strip_leading_zeros(b_digits)

        if a_num == b_num:
            return MatchType.EXACT_MATCH, True

        # 2. Base account match
        a_base = cls._strip_leading_zeros(
            cls._extract_digits(cls._extract_base_account(str(a)))
        )
        b_base = cls._strip_leading_zeros(
            cls._extract_digits(cls._extract_base_account(str(b)))
        )

        if a_base and a_base == b_base:
            return MatchType.BASE_MATCH, True

        # 3. Last-4 match (only if no conflicting suffix)
        if (
            len(a_digits) >= cls.LAST_N
            and len(b_digits) >= cls.LAST_N
            and a_digits[-cls.LAST_N :] == b_digits[-cls.LAST_N :]
        ):
            return MatchType.LAST4_MATCH, True

        return MatchType.NO_MATCH, False
