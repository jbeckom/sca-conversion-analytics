# Business Rules


## Opportunity Definition

A job is considered an SCA opportunity when either:

1. The customer does not have an active SCA on the job date.
2. The job is the final included maintenance visit on the active SCA.


## Preferred Data Sources

- `customer_id`
- `maintenance_agreement_id`
- `maintenance_occurrence_id`
- `job_type`
- `start_time`
- `completed_at`
- `assignments`


## Data Source Rules

### FieldPulse Job Notes

The `notes` field is entered manually by CSR/Dispatch personnel.

Because this field is free-form test, it must not be used for business logic.

It may be useful for debugging or manual investigation only.

---

### Datetime Parsing

FieldPulse currently returns two datetime formats:

- `YYYY-MM-DD HH:MM:SS`
- `YYYY-MM-DDTHH:MM:SS.ffffffZ`

The shared datetime parser is responsible for handling both formats.

All application code should use the shared parser rather than parsing dates directly.