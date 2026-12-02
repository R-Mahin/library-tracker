# Pull Request: `feature/borrow-return` -> `main`

## What This Module Does
- Implements FR3 (`GET/POST /borrow`) and FR4 (`GET/POST /return`) in `app/routes_borrow.py` with `borrow.html` and `return.html`.

## Tests Covering It
- `tests/test_borrow_return.py::test_borrow_and_return_late_fee_route` (tests copy exhaustion and 2 taka/day late fee via Flask test client)

## Pattern Used
- Facade (`LibraryService.borrow_book` and `LibraryService.return_book`) + Strategy (`FineStrategy`).
