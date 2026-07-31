from src.utils.datetime import parse_date, parse_datetime
from src.utils.money import parse_money
from src.utils.id import clean_id
from src.utils.address import normalize_address
from dataclasses import dataclass, asdict
from datetime import date, datetime
from typing import Any


@dataclass
class Agreement:
    """
    Normalized SCA agreement model.

    This represents the business concept of an agreement, not the raw FieldPulse CSV row.
    """

    agreement_id: int | None
    customer_id: int | None
    agreement_number: str | None
    agreement_type: str | None
    status: str | None
    start_date: date | None
    end_date: date | None
    created_at: datetime | None
    sold_by: str | None
    location_address: str | None
    normalized_location_address: str | None
    annual_price: float | None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)

        for field in ["start_date", "end_date", "created_at"]:
            if data[field]:
                data[field] = data[field].isoformat()

        return data
    
    def validate(self) -> list[str]:
        """
        Validate required agreement fields.

        This is intentionally lightweight for now.
        A broader validation and exception reporting layer will be added later.
        """
        errors: list[str] = []

        if self.agreement_id is None:
            errors.append("Missing agreement_id")

        if self.customer_id is None:
            errors.append("Missing customer_id")

        if self.start_date is None:
            errors.append("Missing start_date")

        if not self.normalized_location_address:
            errors.append("Missing location address")

        if (
            self.start_date is not None
            and self.end_date is not None
            and self.end_date < self.start_date
        ):
            errors.append("Agreement end date is before start date")

        return errors
    
    @classmethod
    def from_csv(cls, row: dict[str, Any]) -> "Agreement":
        """
        Create an Agreement from a FieldPulse SCA CSV row.
        """
        return cls(
            agreement_id=clean_id(row.get("#ID")),
            customer_id=clean_id(row.get("Customer #")),
            agreement_number=str(row.get("#ID")).strip() if row.get("#ID") else None,
            agreement_type=row.get("Title"),
            status=row.get("Status"),
            start_date=parse_date(row.get("SCA Start Date")),
            end_date=parse_date(row.get("SCA End Date")),
            created_at=parse_datetime(row.get("Created At")),
            sold_by=row.get("Sold By"),
            location_address=row.get("Location Address"),
            normalized_location_address=normalize_address(
                row.get("Location Address")
            ),
            annual_price=parse_money(row.get("Total Annual Fee")),
        )
    
    @property
    def is_canceled(self) -> bool:
        """
        Return True when the agreement status is Canceled.
        """
        return str(self.status).strip().lower() == "canceled"