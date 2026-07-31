from collections import defaultdict

from src.models import Agreement, CustomerTimeline, ServiceLocation


def build_customer_timelines(
        agreements: list[Agreement],
) -> dict[int, CustomerTimeline]:
    """
    Group normalized agreements into customer timelines.
    """
    grouped: dict[int, list[Agreement]] = defaultdict(list)

    for agreement in agreements:
        if agreement.customer_id is None:
            continue

        grouped[agreement.customer_id].append(agreement)

    return {
        customer_id: CustomerTimeline(
            customer_id=customer_id,
            agreements=customer_agreements,
        )
        for customer_id, customer_agreements in grouped.items()
    }


def build_service_locations (
        agreements: list[Agreement],
) -> dict[tuple[int, str], ServiceLocation]:
    """
    Group normalized agreements by customer and service location.

    The dictionary key is:
        (customer_id, normalized_location_address)
    """
    locations: dict[tuple[int,str], ServiceLocation] = {}
    skipped_missing_address = 0

    for agreement in agreements:
        if agreement.customer_id is None:
            continue

        if not agreement.normalized_location_address:
            skipped_missing_address += 1
            continue

        key = (
            agreement.customer_id,
            agreement.normalized_location_address,
        )

        if key not in locations:
            locations[key] = ServiceLocation(
                customer_id=agreement.customer_id,
                original_address=agreement.location_address or "",
                normalized_address=agreement.normalized_location_address,
            )

        locations[key].add_agreement(agreement)

    if skipped_missing_address:
        print(f"Skipped {skipped_missing_address:,} agreements without service-location addresses.")

    return locations