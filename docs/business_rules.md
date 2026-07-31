# Business Rules

## Agreement Rules

### Agreement Identity

Agreement IDs uniquely identify maintenance agreements.

Duplicate Agreement IDs within the same report are excluded from analytics and recorded as validation issues.

---

### Agreement Coverage

Agreement coverage begins on the Agreement Start Date.

Agreement coverage ends ont eh Agreement End Date.

Coverage is inclusive of both dates.

### Overlapping Agreements

Multiple overlapping agreements at a single service location are reported but are not automatically considered invalid.

Some customers legitimately maintain multiple agreements for separate buildings for service areas.

Future analytics may classify overlap as additional business requirements become available.

---

## Service Location Rules

A customer may own multiple service locations.

Service locations are uniquely identified by:

- Customer ID
- Normalized Service Address

Address Line 2 is considered part of the service location identity whenever present.

Agreement history is evaluatged independently for each service location.

---

## Opportunity Rules

A job is considered an SCA opportunity when either:

1. The service location has no active agreement on the job date.

2. The job represents the final included maintenance visit on the active agreement.

Opportunity calculations operate at the ServiceLocation level rather than the customer level.

---

## Validation Rules

The following conditions prevent an agreement from entering the analytics engine:

- Missing Customer ID
- Missing Service Address
- Missing Agreement Start Date
- Agreement End Date precedes Agreement Start Date
- Duplicate Agreement ID

Validation failures are preserved as ValidationIssue objects.

---

## Data Source Assumptions

### FieldPulse Job Notes

The `notes` field is free-form text entered manually by CSR/Dispatch personnel.

Because the field is not standardized, it must never be used as business logic.

It may be used only for debugging or manual investigation.