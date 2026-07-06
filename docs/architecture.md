# Architecture


## Goal

Build a reusable analytics engine for identifying SCA sales opportunities and calculating conversion rates.


## Planned Structure

```text
sca-conversion-analytics/
├── data/
│   ├── incoming/
│   ├── processed/
│   └── archive/
├── docs/
├── output/
├── src/
│   ├── api_client.py
│   ├── config.py
│   ├── job_loader.py
│   ├── sca_loader.py
│   ├── inspect_tools.py
│   └── main.py
└── tests/
```


## Planned Core Modules

Future modules:

- `models.py`
- `job_normalizer.py`
- `timeline_buider.py`
- `opportunity_detector.py`
- `conversion_engine.py`
- `reporting.py`


## Design Principles

- small, testable steps
- Clear separation between API access, data loading, normalization, business logic, and reporting
- Structured data over free-text interpretation
- Configuration-driven business rules where possible
- No raw customer data committed to GitHub


