from collections import defaultdict

from src.models import Agreement, CustomerTimeline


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