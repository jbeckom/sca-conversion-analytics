from dataclasses import dataclass, asdict
from typing import Any
from datetime import datetime
from src.models.assignment import Assignment
from src.utils.datetime import parse_datetime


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
    

