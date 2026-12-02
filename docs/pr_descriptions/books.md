# Pull Request: `feature/books` -> `main`

## What This Module Does
- Implements FR1: Add and list books (`GET /books` and `POST /books`) with `app/routes_books.py`, `app/templates/base.html`, `app/templates/books.html`, and `create_app` in `app/__init__.py`.

## Tests Covering It
- `tests/test_books.py::test_books_get_and_post` (Flask test client)

## Pattern Used
- Repository pattern (`BookRepository`) and Application Factory (`create_app`).
