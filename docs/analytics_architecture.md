# Analytics Architecture


## Purpose

This project is intended to become a reusable analytics platform for operational reporting and business intelligence.

The initial implementation focuses on Safety & Comfort Agreement conversion analytics.  However, the architecture should support future operational analytics without requiring each new use case to rebuild data loading, normalization, validation, or core business models.


## Architectural Principles

### Normalize Once

External data should be converted into consistent internal forms as early as possible.

FieldPulse API responses and CSV exports may represent identifiers, dates, currency, addresses, and other values differently.  These differences should be resolved by loaders and normalization utilities before the data reaches the analytics layer.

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

Core business concepts should be represented as reusable models that can support multiple analytics modules.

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

### Immutable Domain Objects

Analytics should operate on immutable domain models rather than mutable dictionaries or DataFrames.

Domain models encapsulate both business state and business behavior while remaining independent from data-source implementations.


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
- FieldPulse CSV exports

Additional sources may be incorporated later without changing core analytics rules.

### Loaders

Loaders are responsible for:

- Reading source data
- Mapping source fields
- Calling normalization utilities
- Constructing domain objects
- Filtering records that should not enter the analytics workflow
- Reporting invalid or excluded records

Loaders should not contain analytics calculations.

### Normalization

Shared utilities normalize source values into consistent internal representations.

Current normalization responsibilities include:

- Dates and datetimes
- Identifiers
- Currency values
- Addresses

Normalization utilities should remain independent of individual analytics modules.

### Validation

Validation determines whether normalized records are suitable for analysis.

Current validation is primarily implemented within domain models and loaders.  As the project grows, this may evolve into a broader validation and data-quality reporting layer.

Validation produces structured ValidationIssue objects that preserve the original source information, validation failures, and duplicate detection results.

This allows invalid record to be excluded from analytics while remaining fully traceable for reporting and debugging.

Examples include:

- Missing agreement identifiers
- Missing customer identifiers
- Missing service-location addresses
- Invalid data ranges
- Duplicate identifiers
- Overlapping active agreements

These models provide normalized representations of business entities and expose behavior needed by business rules.


## Domain Hierarchy

The analytics engine currently organizes agreement history using the following hierarchy:

The current structure:

```
Customer
    └── Service Locations
            ├── Agreements
            └── Jobs
```

Each ServiceLocation owns its own chronological agreement history.

This architecture reflect the business reality that a customer may own multiple service locations while agreement coverage is evaluated independently for each property.

Future models may include:

- `JobTimeline`
- `Opportunity`
- `CustomerHistory`
- `Equipment`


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
- Service-location analysis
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

The analytics platform currently supports:

### Data Loading 

- FieldPulse API authentication
- SCA CSV ingestion
- Job API retrieval

### Normalization

- Date parsing
- Datetime parsing
- Identifier normalization
- Currency normalization
- Address normalization

### Validation

- Missing Customer ID detection
- Missing Service Location detection
- Missing Agreement Start Date detection
- Invalid date range detection
- Duplicate Agreement ID detection
- Structured ValidationIssue reporting

### Domain Models

- Agreement
- ServiceLocation
- ValidationIssue

### Timeline Construction

- Service-location grouping
- Chronological agreement timelines
- Active-agreement lookup
- Agreement overlap detection

The analytics engine now operates on normalized ServiceLocation objects rather than customer-only agreement collections.


## Next Architectural Milestone

With the ServiceLocation architecture complete, development shifts toward opportunity detection.

The nex tmajor milestones are:

1. Build Job domain timelines.
2. Associate jobs with ServiceLocation objects.
3. Determine agreement coverage at the time of each job.
4. Identify SCA sales opportunities.
5. Measure conversion performance.
6. Expand validation reporting and overlap classification.

The current architecture is intended to support additional operational analytics beyond SCA conversion with minimal architectural change.