# Pull Request: `feature/members` -> `main`

## What This Module Does
- Implements FR2: Register and list members (`GET /members` and `POST /members`) with `app/routes_members.py` and `app/templates/members.html`.

## Tests Covering It
- `tests/test_members.py::test_members_get_and_post` (Flask test client)

## Pattern Used
- Repository pattern (`MemberRepository`) via modular Flask Blueprint (`members_bp`).
