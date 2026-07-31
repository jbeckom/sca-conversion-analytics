from datetime import date, datetime
from typing import Any


def parse_datetime(value: str | None) -> datetime | None:
    """Parse supported datetime values from FieldPulse exports."""

    if value is None:
        return None

    if isinstance(value, datetime):
        return value

    text = str(value).strip()

    if not text or text.lower() == "nan" or text == "-":
        return None

    formats = (
        "%B %d, %Y, %I:%M %p",
        "%b %d, %Y, %I:%M %p",
        "%Y-%m-%d %H:%M:%S",
    )

    for datetime_format in formats:
        try:
            return datetime.strptime(text, datetime_format)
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
    - 6-Jul-26
    - 7/6/26
    - 7/6/2026
    """
    if value is None:
        return None
    
    value = str(value).strip()

    if not value or value.lower() == "nan" or value == "-":
        return None
    
    formats = [
        "%Y-%m-%d",
        "%B %d, %Y",
        "%b %d, %Y",
        "%d-%b-%y",
        "%m/%d/%y",
        "%m/%d/%Y",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue

    raise ValueError(f"Unsupported date format: {value}")
