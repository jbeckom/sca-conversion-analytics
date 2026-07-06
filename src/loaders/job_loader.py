from src.api.fieldpulse import FieldPulseClient


def get_jobs_sample(limit: int = 25):
    """
    Retrieve a small sample of jobs from FieldPulse.
    Endpoint may need adjustment after confirming API docs.
    """
    client = FieldPulseClient()

    params = {
        "limit": limit,
    }

    return client.get("/jobs", params=params)


def inspect_job_schema(limit: int = 1):
    """
    Pull a small job sample and print available fields.
    """
    jobs = get_jobs_sample(limit=limit)

    print("Raw jobs response:")
    print(jobs)

    return jobs 