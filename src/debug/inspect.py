from src.loaders.sca_loader import inspect_sca_file, load_sca_csv, load_agreements
from src.loaders.timeline_builder import build_customer_timelines, build_service_locations
from src.api.fieldpulse import FieldPulseClient
from src.loaders.job_loader import inspect_job_schema
from src.models import Job, Agreement, ValidationIssue


def inspect_api_connection():
    client = FieldPulseClient()
    result = client.test_connection()
    print("API connection successful")
    print(result)


def inspect_sca(path: str):
    inspect_sca_file(path)


def inspect_jobs():
    inspect_job_schema(limit=1)


def inspect_normalized_job():
    raw = inspect_job_schema(limit=1)

    job_data = raw["response"][0]

    job = Job.from_api(job_data)

    print("Normalized job:")
    print(job)

    print("\nAs dictionary:")
    print(job.to_dict())

    print(f"\nPrimary Technician ID: {job.primary_technician_id}")
    print(f"Is maintenance job: {job.is_maintenance_job}")


def inspect_normalized_agreement(path: str):
    df = load_sca_csv(path)
    
    row = df.iloc[0].to_dict()
    agreement = Agreement.from_csv(row)

    print("Normalized agreement:")
    print(agreement)

    print ("\nAs dictionary:")
    print(agreement.to_dict())


def inspect_agreements(path: str, limit: int=5):
    agreements = load_agreements(path)

    print(f"Loaded {len(agreements):,} normalized agreements")

    for agreement in agreements[:limit]:
        print("-" * 60)
        print(agreement)

        print(f"Location Address    : {agreement.location_address!r}")
        print(f"Normalized Address : {agreement.normalized_location_address!r}")

        print("\nAs dictionary:")
        print(agreement.to_dict())


def inspect_customer_timelines(path: str, limit: int = 5) -> None:
    agreements = load_agreements(path)
    timelines = build_customer_timelines(agreements)

    print(f"Built {len(timelines):,} customer timelines")

    for timeline in list(timelines.values())[:limit]:
        print("-" * 60)
        print(f"Customer ID: {timeline.customer_id}")
        print(f"Agreement count: {len(timeline.agreements)}")

        for agreement in timeline.agreements:
            print(
                f"  {agreement.agreement_id}: "
                f"{agreement.start_date} through {agreement.end_date}"
            )


def inspect_service_locations(
        path: str,
        limit: int = 5,
) -> None:
    agreements = load_agreements(path)
    locations = build_service_locations(agreements)

    customer_ids = {location.customer_id for location in locations.values()}

    print(f"Built {len(locations):,} service locations")
    print(f"Across {len(customer_ids):,} customers")

    for location in list(locations.values())[:limit]:
        print("-" * 60)
        print(f"Customer ID       : {location.customer_id}")
        print(f"Original Address  : {location.original_address}")
        print(f"Normalized Address: {location.normalized_address}")
        print(f"Agreement count   : {len(location.agreements)}")

        for agreement in location.agreements:
            print(
                f"  {agreement.agreement_id}:  "
                f"{agreement.start_date} through {agreement.end_date}"
            )


def inspect_agreement_overlaps(path: str) -> None:
    validation_issues: list[ValidationIssue] = []

    agreements = load_agreements(
        path,
        validation_issues=validation_issues,
    )
    locations = build_service_locations(agreements)

    print(f"Captured {len(validation_issues):,} validation issues")

    for issue in validation_issues[:5]:
        print(
            f"  Row {issue.row_number}, "
            f"Agreement {issue.agreement_id}: "
            f"{', '.join(issue.errors)}"
        )