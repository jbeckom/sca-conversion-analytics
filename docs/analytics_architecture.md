# Analytics Architecture


## Purpose

This project is intended to become a reusable analytics platform for operational reporting and business intelligence.

The initial implementation focuses on Safety & Comfort Agreement conversion analytics.  However, the architecture should support future operational analytics without requiring each new use case to rebuild data loading, normalization, validation, or core business models.


## Architectural Principles

### Normalize Once

External data should be converted into consistent internal forms as early as possible.

FieldPulse API responses and CSV exports may represent identifiers, dates, currency, addresses, and other values differently.  These differences should be resolved by loaders and normalization utilities before the data reaches tghe analytics layer.

### Validate Early

Invalid, incomplete, or contradictory data should be identified near the point of ingestion.

Validation should distinguish between:

- Records that must be excluded
- Records that may be retained with warnings
- Valid records that can proceed to analysis

### Do Not Analyze Raw Data

Analytics modules should consume normalized domain objects rather than raw API responses, CSV rows, or pandas records.

This keeps source-specific formatting and field mapping separate from business rules.

### Separate Business Rules from Data Sources

Business rules should not depend on whether data originated from FieldPulse API, a CSV export, or another future source.

For example, the definition of an active agreement should operate on an `Agreement` object rather than directly inspecting a CSV field.

### Build Reusable Domain Models

Core business concepts should be represented as reusablee models that can support multiple analytics modules.

Examples include:

- Customer
- Service Location
- Agreement
- Job
- Assignment
- Customer History
- Opportunity

### Preserve Traceability

Normalized objects and analytics results should retain enough source information to trace a result back to the originating customer, agreement, job, location, or source file.


## Architecture Overview

```
Data Sources
    ↓ 
Loaders 
    ↓ 
Normalization
    ↓ 
Validation
    ↓   
Domain Models
    ↓    
Business Rules
    ↓ 
Analytics Modules 
    ↓ 
Reporting
```


## Current Layers

### Data Sources

Current data sources include:

- FieldPulse API
- FieldPuslse CSV exports

Additional sources may be incorporated later wihtout changing core analytics rules.

### Loaders

Loaders are responsible for:

- Reading source data
- Mapping source fields
- Calling normalization utilities
- Constructing domain objects
- Filtering records that should not enter the analytics workflow
- Reporting invalid or excluded records

Loaders should not contain analytics calculations.

### Normailization

Shared utilities normalize source values into consistent internal representations.

Current normalization responsibilities include:

- Dates and datetimes
- Identifiers
- Currency values
- Addresses

Normalizatioln utilities should remain independent of individual analytics modules.

### Validation

Validation determines whether normalized records are suitable for analysis.

Current validation is primarily implemented within domain models and loaders.  As the project grows, this may evolve into a broader validation and data-quality reporting layer.

Examples include:

- Missing agreement identifiers
- Missing customer identifiers
- Missing service-location addresses
- Invalid data ranges
- Duplicate identifiers
- Overlapping active agreements

These models provide normalized representations of business entities and expose behavior needed by business rules.


## Planned Domain Evolution

Agreement coverage must ultimately be evaluated by both customer and service location.

The current structure:

```
Customer
    └── Agreements

will evolve toward:

Customer
    └── Service Locations
            ├── Agreements
            └── Jobs
```

This reflects the business rule that a customer may own multiple service locations, while each location should have no more than one active agreement atg a given time.

Planned models include:

- `ServiceLocation`
- `ServiceLocationTimeline`
- `CustomerHistory`
- `Opportunity`

`CustomerTimeline` may be refactored or replaced as the service-location hierarchy is implemented.


## Business Rules Layer

The business-rules layer will evaluate normalized domain objects.

Planned responsibilities include:

- Determining whether an agreement was active on a given date
- Matching jobs to service locations
- Determining whether a location was covered at the time of a job
- Detecting overlapping agreements
- Identifying the final included maintenance visit
- Determining whether a job represents an SCA sales opportunity
- Determining whether an opportunity converted

Business rules should remain separate from loading, normalization, and reporting.


## Analytics Modules

This first analytics module will calculate SCA conversion performance.

Future modules may include:

- Technician performance
- Agreement retention
- Membership renewal analysis
- Callback analysis
- Revenue analysis
- Customer history analysis
- Service-location analysys
- Operational capacity and workload analysis

Each analytics module should consume the same normalized domain objects and shared business rules.


## Reporting Layer

The reporting layer will convert analytics results into usable objects.

Potential outputs include:

- Console inspection reports
- CSV exports
- Exception reports
- Summary reports
- Technician scorecards
- Management dashboards
- Scheduled operational reporting

Reporting should display analytics results but should not define the underlying business rules.


## Current Implementation Status

The project currently supports:

- FieldPulse API authentication
- SCA CSV ingestion
- Job API retrieval
- Agreement normalization
- Job normalization
- Share date, identifier, currency, and address utilities
- Initgial agreement validation
- Canceled-agreement filtering
- Customer agreement timeline construction
- Active-agreement lookup by date


## Next Architectural Milestone

The next milestone is the introduction of the service-location domain.

This milestone will include:

1. Creating the `ServiceLocation` model.
2. Grouping agreements by customer and normalized service address.
3. Building service-location agreement timelines.
4. Detecting overlapping agreements with the same service location.
5. Profiling the normalized agreement data before opportunity logic is introduced.

Once this foundation is complete, jobs can be matched to service locations and evaluated by the opportunity engine.