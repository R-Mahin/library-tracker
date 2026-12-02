# Pull Request: `feature/api-docs` -> `main`

## Summary
- Initialized `Swagger(app)` in `app/__init__.py` to serve OpenAPI docs at `/apidocs/`.
- Added YAML docstrings to every route (`/`, `/books`, `/members`, `/borrow`, `/return`, `/search`, `/overdue`).
- Added `docs/learning_log_template.md` (blank template for the student) and `docs/swagger_notes.md`.
- Added `tests/test_api_docs.py` to verify `/apidocs/` and `/apispec_1.json`.
