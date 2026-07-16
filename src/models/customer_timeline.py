from dataclasses import dataclass, field
from datetime import date

from src.models.agreement import Agreement


@dataclass
class CustomerTimeline:
    """
    Chronological agreement history for one customer.

    THis model provides reusable timeline queries for analytics modules 
    that need to understand a customer's agreement status on a specific date.
    """
    
    customer_id: int
    agreements: list[Agreement] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.agreements.sort(
            key=lambda agreement: agreement.start_date or date.min
        )

    def add_agreement(self, agreement: Agreement) -> None:
        """
        Add an agreement and preserve chronological ordering.
        """
        if agreement.customer_id != self.customer_id:
            raise ValueError(
                f"Agreement customer_id {agreement.customer_id} "
                f"does not match timeline customer_id {self.customer_id}"
            )
        
        self.agreements.append(agreement)
        self.agreements.sort(
            key=lambda item: item.start_Date or date.min
        )

    def active_agreement(self, on_date: date) -> Agreement | None:
        """
        Return the agreement covering the supplied date.

        An agreement with no end date is treated as perpetual.
        """
        for agreement in self.agreements:
            if agreement.start_date is None:
                continue

            starts_on_or_before = agreement.start_date <= on_date
            ends_on_or_after = (
                agreement.end_Date is None
                or agreement.end_date >= on_date
            )

            if starts_on_or_before and ends_on_or_after:
                return agreement
            
        return None
    
    def was_covered(self, on_date: date) -> bool:
        """
        Return whether the customer had 
        active agreement coverage on supplied date.
        """
        return self.active_agreement(on_date) is not None