# Architecture


## Goal

Build a reusable analytics engine for identifying SCA sales opportunities and calculating conversion rates.


## Planned Core Modules

Future modules:

- `models.py`
- `job_normalizer.py`
- `timeline_buider.py`
- `opportunity_detector.py`
- `conversion_engine.py`
- `reporting.py`



## Architecture Overview

The project follows a modular architecture that separates responsibilities into distinct packages.

```text
src/
├── api/
├── debug/
├── loaders/
├── models/
├── utils/
├── config.py
└── main.py
```

### api/

Contains all communication with external systems.

Currently:

- FieldPulse API

Future integrations may include:

- Microsoft Graph
- SharePoint
- PowerBI

---

### debug/

Developer utilities used to inspect API responses, normailzed objects, and intermediate processing.

These modules are intended for development and troubleshooting and are not part of the production analytics workflow.

---

### loaders/

Responsible for importing raw data into the application.

Loaders should focus exclusively on reading data from external sources.

Business logic should not exist in loader modules.

---

### models/

Contains the application's business domain models.

These dataclasses represent normalized business objects rather than raw API or CSV records.

Each model is responsible for contructing itself from its native source.

Examples:

- `Job.from_api()`
- `Agreement.from_csv()`

---

### utils/

Shared helper functions used throughout the application.

Examples include:

- datetime parsing
- CSV helpers
- formatting utilities

Utility modules hsould remain independent of business logic.


## Design Principles

The project follows several core principles.

### Normalize Early

External data should be normalized immediately after loading.

The rest of the application should never rely on FieldPulse API repsonses or CSV structures.

---

### Domain Models

Business logic operates exclusively on normalized dataclass models.

This isolates the application from the underlying data source.

---

### Separation of Responsibilities

Each package has a single responsibility.

- API communication
- Data loading
- Data normalization
- Business logic
- Reporting

These concerns should remain independent whenever practical.

---

### Small, Testable Components

Each module should have a clearly defined responsibility and be independently testable.


## Current Domain Models

- Agreement
- Assignment
- Job
- Customer Timeline

Agreement data is normalized during loading and grouped into chronological customer timelines for downstream analytics.


## Utilities

- `datetime.py`
- `money.py`
- `id.py`
- `address.py`


## Analytics Processing Pipeline

The analytics engine follows a staged processing pipeline desinged to isolate responsibilities and improve maintainability.

```
FieldPulse CSV
        │
        ▼
CSV Loader
        │
        ▼
Normalization
        │
        ▼
Validation
        │
        ▼
Agreement Objects
        │
        ▼
Service Location Builder
        │
        ▼
Agreement Timelines
        │
        ▼
Analytics Engine
        │
        ▼
Reporting / Metrics
```

Each stage performs a single responsibility before passing immutable domain objects to the next stage.