from src.loaders.sca_loader import inspect_sca_file
from src.api.fieldpulse import FieldPulseClient
from src.loaders.job_loader import inspect_job_schema
from src.models import Job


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