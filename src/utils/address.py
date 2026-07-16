import re
from typing import Any


def normalize_address(value: Any) -> str | None:
    """
    Lightly normalize an address for consistent matching.

    This intentionally avoids fuzzy matching or changing street abbreviations.
    It only standardizes whitespace and casing.
    """
    if value is None:
        return None
    
    address = str(value).strip()

    if not address or address.lower() in {"nan", "none"} or address == "-":
        return None
    
    address = address.replace("\n", " ")
    address = re.sub(r"\s+", " ", address)

    return address.casefold()