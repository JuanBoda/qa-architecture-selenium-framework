# QA Architecture Selenium Framework

Portfolio project inspired by work performed as a QA Tester within an Architecture Team at Globant. The goal is to demonstrate an automation framework with Python, Selenium, PostgreSQL, and CI/CD focused on validating a unified component platform.

This repository is a safe public simulation: it does not contain proprietary code, real credentials, business data, or internal flows from previous employers.

## Context

In a shared component platform, the challenge is not validating a single isolated screen. The goal is to ensure reusable components behave consistently across products and that their status is correctly recorded in the backend.

This project represents that scenario with a `Shared Component Catalog`: a local HTML mini app that allows reusable components to be registered and their persistence to be validated in PostgreSQL.

## What It Demonstrates

- Page Object Model architecture with an additional Component Object layer.
- Selenium WebDriver for UI validation.
- Pytest fixtures for reusable browser and database setup.
- Data integrity validation with SQL and PostgreSQL.
- GitHub Actions pipeline with ephemeral infrastructure and an HTML report.

## Structure

```text
.
├── .github/workflows/main.yml
├── config/
├── database/
├── demo_app/
├── docs/
├── pages/
├── tests/
└── utils/
```

## Technologies

- Python 3.11
- Selenium WebDriver 4
- Pytest
- PostgreSQL
- Docker Compose
- GitHub Actions

## Local Execution on Windows

Create the virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

Start PostgreSQL with Docker:

```powershell
docker compose up -d
```

Run the tests:

```powershell
pytest --headless --html=report.html --self-contained-html
```

## Documentation

- [Architecture](docs/architecture.md)
- [Test Strategy](docs/test-strategy.md)

## CV Alignment

This project supports the Globant experience described in my CV: designing and implementing automated frameworks with Python and Selenium for a unified component platform, integrating test suites into CI/CD, and validating data integrity with SQL/PostgreSQL.
