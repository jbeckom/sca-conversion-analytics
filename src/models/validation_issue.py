from dataclasses import dataclass


@dataclass
class ValidationIssue:
    source_file: str
    row_number: int
    agreement_id: int | None
    customer_id: int | None
    errors: list[str]
    issue_code: str | None = None


