# Library Tracker

![CI](https://github.com/<your-username>/library-tracker/actions/workflows/ci.yml/badge.svg)

Library Tracker is a simple Flask and SQLite web application for managing a small library. Librarians can add and search books, register members, record book borrowings, calculate overdue late fees (2 taka per day after a 14-day loan), and view an overdue borrowings report.

## Setup

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python run.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Test

```bash
pytest --cov=app
```

## API Docs

Interactive Swagger / OpenAPI documentation is available at:
`http://127.0.0.1:5000/apidocs`

## Documentation

- **Architecture & Design Patterns:** [docs/design_patterns.md](docs/design_patterns.md)
- **Process Model:** [docs/process_model.md](docs/process_model.md)

## Branch Naming

- `feature/<short-name>`
- `fix/<short-name>`
- `docs/<short-name>`

## AI Tool Usage

AI tools (Antigravity) were used to generate parts of the code and documentation. The student reviewed and can explain all code.
