# Merge Conflict Log

## Conflict: `feature/fine-rules-b` into `main`

- **Conflicting file:** `app/fines.py` (in `PerDayFine.__init__`)
- **What `main` (via `feature/fine-rules-a`) changed:** Updated the default fine rate from `2` taka/day to `5` taka/day (`rate: int = 5`).
- **What `feature/fine-rules-b` changed:** Updated the same line from `2` taka/day to `3` taka/day (`rate: int = 3`).
- **How it was resolved:** Removed the Git conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`) and restored `rate: int = 2` (2 taka/day) as the agreed rate specified in requirement FR4, then ran `pytest` to confirm all tests pass before committing the merge.
