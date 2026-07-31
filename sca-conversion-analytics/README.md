# SCA Conversion Analytics

Analytics project for measuring SCA membership conversion percentage based on qualified sales opportunities.


## Objective

Determine how often SCA membership opportunities convert into sold memberships.

An opportunity is defined as:

1. A job/call where the customer did not have an active SCA at thte time of the call.
2. A job/call that represents the final included maintenance visit on an active SCA.


## Important Business Rules

- FieldPulse SCA exports contain two header rows.  The actual column headers begin on row 2, so CSV imports should use `header=1`.
- Job notes are entered by CSR/Dispatch and are not reliable enough for business logic.
- Opportunity logic should not rely on free-text job notes.
- Job records from the API include `maintentance_agreement_id`, which should be used whenever possible to connect jobs to agreements.
- Job records also include `maintenance_occurrence_id`, which may help identify maintenance visit sequencing.


## Current Project Status

### Completed

- Project scaffold created
- Python 3.12 environment created via Homebrew
- FieldPulse API authentication confirmed
- SCA CSV loading and normalization complete
- Job API sample retrieval and normalization complete
- Agreement dataclass implemented
- CustomerTimeline model implemented
- Customer timeline construction complete
- Shared parsing utilities implemented
    - Dates
    - IDs
    - Currency
    - Addresses
- Initial validation framework implemented
- Agreement filtering (Canceled / Invalid) implemented

### In Progress

- Evolving project architecture into a reusable Operations Analytics platform.
- Refining domain models around Customer, Service Location, Agreements, and Jobs.

### Next planned steps

1. Introduce Service Location model and timelines.
2. Build Customer History model.
3. Profile agreement data for edge cases.
4. Detect overlapping agreements.
5. Normalize job timelines by service loacation.
6. Build opportunity detection engine.
7. Build SCA conversion analytics.
8. Expand reusable analytics framework for future operational reporting.


## Python Version

This project uses Python 3.12 installed via Homebrew.

Create the virtual environment with:

```bash
/opt/homebrew/bin/python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Optional but helpful - add a `.python-version` file:

```bash
echo "3.12" > .python-version
```


## Development Philosophy

This project is developed using and iterative, test-driven approach.

Development follows these general steps:

1. Retrieve raw data.
2. Inspect the source data.
3. Normalize into business models.
4. Implement business logic.
5. Validate results.
6. Expand reporting capabilities.

Each milestone should represent a stable, testable checkpoint before being committed to source control.