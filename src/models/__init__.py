from .assignment import Assignment
from .job import Job


"""
Business domain models.

These dataclasses represent the normailized objects used throughout the application, independent of underlying FieldPulse API or CSV formats.
"""


__all__ = [
    "Assignment",
    "Job",
]