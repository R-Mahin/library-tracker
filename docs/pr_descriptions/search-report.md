# Pull Request: `feature/search-report` -> `main`

## What This Module Does
- Implements FR5 (`GET /search?q=`) and FR6 (`GET /overdue`) in `app/routes_reports.py` with `search.html` and `overdue.html`.

## Tests Covering It
- `tests/test_search_report.py::test_search_and_overdue_routes` (Flask test client)

## Pattern Used
- Repository pattern (`BookRepository.search`, `BorrowingRepository.list_overdue`) via modular Flask Blueprint (`reports_bp`).

## PR Review Checklist
- [x] Routes stay thin and delegate queries to repositories
- [x] `GET /search?q=` handles empty and non-empty query strings
- [x] `GET /overdue` lists only unreturned borrowings past due date
- [x] All unit and route tests pass (`pytest`)
- [ ] Reviewer approval on GitHub (leave PR open on GitHub until student review)
