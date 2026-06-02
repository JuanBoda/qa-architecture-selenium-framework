# QA Architecture Selenium Framework

![CI](https://github.com/JuanBoda/qa-architecture-selenium-framework/actions/workflows/main.yml/badge.svg)

Portfolio project that demonstrates a QA automation framework with Python, Selenium, Pytest, PostgreSQL, Docker, and GitHub Actions.

The project is based on a safe public simulation of work performed in a QA Architecture context. It does not contain proprietary code, real credentials, business data, or internal flows from previous employers.

## Purpose

The goal is to validate a shared component platform from two angles:

- UI behavior: reusable components should behave consistently in the browser.
- Data integrity: component information should be correctly persisted in PostgreSQL.

The demo app is a local `Shared Component Catalog`, built as a simple HTML interface so the focus stays on the automation architecture rather than on application complexity.

## My Role

In this project I focused on:

- Designing the test automation structure.
- Creating Page Object and Component Object abstractions.
- Connecting UI actions with database validations.
- Preparing a repeatable local setup with Docker Compose.
- Adding a GitHub Actions pipeline that runs the suite and uploads an HTML report.
- Documenting the architecture and test strategy.

## What It Demonstrates

- Page Object Model architecture.
- Component-level abstractions for reusable UI elements.
- Selenium WebDriver browser automation.
- Pytest fixtures for browser and database setup.
- PostgreSQL validation through SQL queries.
- CI execution with GitHub Actions and test report artifacts.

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

## Portfolio Notes

This repository supports the QA Automation experience described in my CV: framework design, Selenium automation, CI/CD execution, and SQL/PostgreSQL validation.

It is intentionally public and simplified. The value is in the structure, testing approach, documentation, and evidence of execution rather than in reproducing any private business system.
