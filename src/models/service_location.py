from dataclasses import dataclass, field
from datetime import date

from src.models.agreement import Agreement


@dataclass
class ServiceLocation:
    """
    Represents one physical service location belonging to a customer.

    Agreements are grouped by customer ID and normalized location address.
    """

    customer_id: int
    original_address: str
    normalized_address: str
    agreements: list[Agreement] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.agreements.sort(
            key=lambda agreement: agreement.start_date or date.min
        )

    def add_agreement(self, agreement: Agreement) -> None:
        """
        Add an agreement to this service location and preserve chronological agreement ordering.
        """
        if agreement.customer_id != self.customer_id:
            raise ValueError(
                "Agreement customer ID does not match service location customer ID"
            )
        
        if agreement.normalized_location_address != self.normalized_address:
            raise ValueError(
                "Agreement address does not match service location address"
            )
        
        self.agreements.append(agreement)
        self.agreements.sort(
            key=lambda item: item.start_date or date.min
        )

    def active_agreement(self, on_date: date) -> Agreement | None:
        """
        Return the agreement active at this location on the supplied date.
        """
        for agreement in self.agreements:
            if agreement.start_date is None:
                continue

            starts_before_or_on_date = agreement.start_date <= on_date
            ends_aftger_or_on_date = (
                agreement.end_date is None
                or agreement.end_date >= on_date
            )

            if starts_before_or_on_date and ends_aftger_or_on_date:
                return agreement
            
        return None
    
    def was_covered(self, on_date: date) -> bool:
        """
        Return whether this service location was covered on the supplied date.
        """
        return self.active_agreement(on_date) is not None


    def find_overlapping_agreements(self,) -> list[tuple[Agreement, Agreement]]:
        """
        Return every pair of agreements whose coverage periods overlap.

        Agreement date ranges are treated as inclusive.  An agreement with no end date is treated as open-ended.
        """
        overlaps: list[tuple[Agreement, Agreement]] = []

        for index, current in enumerate(self.agreements):
            for following in self.agreements[index +1:]:
                if current.start_date is None or following.start_date is None:
                    continue

                current_has_not_ended = (
                    current.end_date is None
                    or following.start_date <= current.end_date
                )

                following_has_not_ended = (
                    following.end_date is None
                    or current.start_date <= following.end_date
                )

                if current_has_not_ended and following_has_not_ended:
                    overlaps.append((current, following))

        return overlaps


    def has_overlapping_agreements(self) -> bool:
        """
        Return True when any agreement coverage periods overlap.
        """
        return bool(self.find_overlapping_agreements())