from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any


def parse_datetime(value: str | None) -> datetime | None:
    """
    Convert a FieldPulse datetime string into a datetime object.

    FieldPulse may return:
    - '2026-07-06 13:15:00'
    - '26-07-06T17:49:57.000000Z"

    Some fields may be null.
    """
    if not value:
        return None
    
    formats = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%fZ"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue

    raise ValueError(f"Unsupported datetime format: {value}")


@dataclass
class Assignment:
    """
    Represents a technician/user assignment on a FieldPulse job.
    """

    assignment_id: int
    user_id: int
    team_id: int | None = None

    @classmethod
    def from_api(cls, data: dict[str, Any]) -> "Assignment":
        return cls(
            assignment_id=data["id"],
            user_id=data["user_id"],
            team_id=data.get("team_id"),
        )
    
    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
    

@dataclass
class Job:
    """
    Normalized job model used by the SCA Conversion Analytics project.

    This is intentionally not a full FieldPulse job model.
    It only includes fields that are relevant to opportunity and conversion analytics.
    """

    job_id: int
    customer_id: int
    job_type: str | None
    status: int | None
    start_time: datetime | None
    end_time: datetime | None
    completed_at: datetime | None
    maintenance_agreement_id: int | None
    maintenance_occurrence_id: int | None
    location_id: int | None
    assignments: list[Assignment]

    @classmethod
    def from_api(cls, data: dict[str, Any]) -> "Job":
        assignments = [
            Assignment.from_api(assignment) for assignment in data.get("assignments", [])
        ]

        return cls(
            job_id=data["id"],
            customer_id=data["customer_id"],
            job_type=data.get("job_type"),
            status=data.get("status"),
            start_time=parse_datetime(data.get("start_time")),
            end_time=parse_datetime(data.get("end_time")),
            completed_at=parse_datetime(data.get("completed_at")),
            maintenance_agreement_id=data.get("maintenance_agreement_id"),
            maintenance_occurrence_id=data.get("maintenance_occurrence_id"),
            location_id=data.get("location_id"),
            assignments=assignments,
        )
    
    @property
    def primary_technician_id(self) -> int | None:
        """
        Return the first assigned user as the primary technician.

        This may need to evolve later if FieldPusle job assignments include multiple techs and we need better attribution logic.
        """
        if not self.assignments:
            return None
        
        return self.assignments[0].user_id
    
    @property
    def is_maintenance_job(self) -> bool:
        """
        Determine whether the job appears to be an SCA maintenance visit.

        This should remain conservative and structured. We are not using the free-text notes for this.
        """
        if self.maintenance_agreement_id:
            return True
        
        if not self.job_type:
            return False
        
        return "SCA" in self.job_type.upper()
    
    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)

        for field in ["start_time", "end_time", "completed_at"]:
            if data[field]:
                data[field] = data[field].isoformat()

        return data
    

