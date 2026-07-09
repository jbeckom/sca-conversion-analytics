from datetime import date, datetime
from typing import Any


def parse_datetime(value: str | None) -> datetime | None:
    """
    Convert a FieldPulse datetime string into a datetime object.

    FieldPulse may return:
    - '2026-07-06 13:15:00'
    - '2026-07-06T17:49:57.000000Z"

    Some fields may be null.
    """
    if not value:
        return None
    
    formats = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S.%fZ"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue

    raise ValueError(f"Unsupported datetime format: {value}")


def parse_date(value: Any) -> date | None:
    """
    Convert FieldPulse CSV date values into date objects.

    FieldPulse may return:
    - 2026-07-06
    - July 6, 2026
    - Jul 6, 2026
    """
    if value is None:
        return None
    
    value = str(value).strip()

    if not value or value.lower() == "nan" or value == "-":
        return None
    
    formats = [
        "%Y-%m-%d",
        "%B %d, %Y",
        "%b %d, %Y"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(value[:10] if fmt == "%Y-%m-%d" else value, fmt).date()
        except ValueError:
            continue

    raise ValueError(f"Unsupported date format: {value}")
