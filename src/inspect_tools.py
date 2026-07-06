from src.sca_loader import inspect_sca_file
from src.api_client import FieldPulseClient
from src.job_loader import inspect_job_schema


def inspect_api_connection():
    client = FieldPulseClient()
    result = client.test_connection()
    print("API connection successful")
    print(result)


def inspect_sca(path: str):
    inspect_sca_file(path)


def inspect_jobs():
    inspect_job_schema(limit=1)