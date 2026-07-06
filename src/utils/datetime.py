from datetime import datetime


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