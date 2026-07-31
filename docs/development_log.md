# Development Log


## Initial Setup

- Create project scaffold.
- Created Python 3.12 virtual environment using Homebrew Python.
- Added initial source modules.
- Confirmed SCA CSV loading.
- Confirmed FieldPulse API authentication.
- Confirmed FieldPusle job API response structure.


## API Findings

Sample job records include:

- `id`
- `customer_id`
- `job_type`
- `start_time`
- `completed_at`
- `maintenance_agreement_id`
- `maintenance_occurrence_id`
- `assignments`

Important findings:

`maintenace_agreement_id` is available on job records, which should allow jobs to be tied directly to SCA agreements.


## Business Logic Notes

The job `notes` field should not be used for analytics logic because it is manually entered and inconsistent.


---

## Milestone: Architecture Refactor

Completed:

- Reorganized project into modular packages.
- Added package-level documentation.
- Created dedicated API, Loader, Model, Utility, and Debug packages.
- Split Job and Assignment into independent dataclass models.
- Added shared datetime parsing utilities.
- Implemented normailzed Job construction via `Job.from_api()`.
- Implemented Assignment construction via `Assignment.from_api()`
- Added helper properties for common job operations.
- Updated imports throught the projects.

Validation:

- Successfully authenticated with the FieldPulse API.
- Successfully retrieved live job data.
- Successfully normalized raw API responses into Job dataclasses.


---

## Milestone: Service Location Architecture

Completed:

- Introduced the ServiceLocation domain model.
- Refactored timeline construction around service locations.
- Added normalized service-address groupings.
- Implemented agreement overlap detection.
- Added ValidationIssue domain model.
- Added duplicate agreement detection.
- Expanded agreement validation.
- Added agreement timeline inspection utilities.

Outcome:

The analytics platform is now centered around individual service locations rather than customers, providing an accurate representation of maintenance agreement history and establishing the foundation for opportunity detection.