# Business Rules


## Opportunity Definition

A job is considered an SCA opportunity when either:

1. The customer does not have an active SCA on the job date.
2. The job is the final included maintenance visit on the active SCA.


## Notes Field

The FieldPulse job `notes` field is not reliable for analytics logic.

Although it may contain useful human-readable context, it is manually entered by CSR/Dispatch and may be inconsistent.

Do not use the note field to determine:

- Active membership status
- Remaining visits
- Expiration date
- Conversion status
- Opportunity eligibility


## Preferred Data Sources

- `customer_id`
- `maintenance_agreement_id`
- `maintenance_occurrence_id`
- `job_type`
- `start_time`
- `completed_at`
- `assignments`