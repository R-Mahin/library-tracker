# Pull Request: `feature/storage` -> `main`

## Summary
- Added `app/db.py` to open `library.db` (or custom path) and initialize `books`, `members`, and `borrowings` tables.
- Added `app/repositories.py` with `BookRepository`, `MemberRepository`, and `BorrowingRepository` using plain SQL.

## Tests
- `tests/test_repositories.py` (3 tests using SQLite `:memory:`)

## Patterns Used
- Repository pattern separating SQLite persistence from domain models and `LibraryService`.
