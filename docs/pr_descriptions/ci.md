# Pull Request: `feature/ci` -> `main`

## Summary
- Added `.github/workflows/ci.yml` running Python 3.11, installing `requirements.txt`, installing Chrome, running `pytest --cov=app --cov-report=term-missing --cov-fail-under=80`, and running `pytest -m ui`.
- Added `tests/test_ui.py` with one headless Selenium test (`@pytest.mark.ui`) and registered the `ui` marker in `pytest.ini`.
- Added `docs/test_report.md` with the real `pytest --cov` output (16 passed, 97.14% coverage).
