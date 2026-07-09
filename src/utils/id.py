from typing import Any


def clean_id(value: Any) -> int | None:
    """
    Convert FieldPulse IDs like '#12345' or '12345' to integers.

    If the value cannot be converted, return None and let the model validation layer decide whether that is acceptable.
    """
    if value is None:
        return None
    
    value = str(value).strip().replace("#", "")

    if not value or value.lower() in ("nan", "none") or value == "-":
        return None
    
    try:
        return int(value)
    except ValueError:
        return None