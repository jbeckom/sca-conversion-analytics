from typing import Any

def parse_money(value: Any) -> float | None:
    """
    Convert FieldPusle currency fields into floats.
    """
    if value is None:
        return None
    
    value = str(value).strip().replace("$", "").replace(",", "")

    if not value or value.lower() == "nan":
        return None
    
    return float(value)