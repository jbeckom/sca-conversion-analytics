from dataclasses import dataclass, asdict
from typing import Any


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
