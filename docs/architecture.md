# QA Architecture Overview

This repository is a portfolio-safe simulation of work performed in a QA Architecture context. It does not include proprietary code, credentials, business data, or internal flows from any previous employer.

## Purpose

The framework demonstrates how a QA team can validate a unified component platform across products with a reusable automation layer.

Core goals:

- Promote technical convergence through shared UI components.
- Keep Selenium interactions inside Page Objects and Component Objects.
- Validate backend data integrity with PostgreSQL.
- Execute the suite in CI/CD with ephemeral infrastructure.

## Layers

- `pages/base_page.py`: common Selenium waits and browser actions.
- `pages/components.py`: reusable component abstractions such as buttons, inputs, and tables.
- `pages/component_catalog_page.py`: page object for the simulated shared component catalog.
- `tests/`: integration scenarios that combine UI behavior and database assertions.
- `database/`: PostgreSQL schema and query helper.
- `.github/workflows/main.yml`: CI pipeline with PostgreSQL service and HTML test report.

## Portfolio Mapping

This project supports the CV experience related to a QA Tester role in an Architecture Team:

- Python and Selenium framework implementation.
- Unified component platform validation.
- CI/CD integration.
- SQL and PostgreSQL data integrity checks.
