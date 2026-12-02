# Pull Request: `feature/core-tdd` -> `main`

## Summary
- Followed TDD (red-green): wrote unit tests first in `tests/test_fines.py` and `tests/test_service.py` using `unittest.mock.Mock` for repositories.
- Implemented `Book`, `Member`, and `Borrowing` in `app/models.py`.
- Implemented `FineStrategy`, `NoFine`, `PerDayFine`, and `get_fine_strategy` in `app/fines.py`.
- Implemented `LibraryService` facade in `app/service.py`.

## Tests
- `tests/test_fines.py` (5 tests)
- `tests/test_service.py` (4 tests, mocked repositories, no real database touched)

## Design Patterns Used
- Strategy (`FineStrategy`, `PerDayFine`, `NoFine`)
- Factory Method (`get_fine_strategy`)
- Facade (`LibraryService`)
