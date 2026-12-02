# Test & Coverage Report

Command run:
```bash
pytest -m "not ui" --cov=app --cov-report=term-missing --cov-fail-under=80
```

- **Passing tests:** 16 passed (1 Selenium `@pytest.mark.ui` test deselected locally and executed in GitHub Actions CI with headless Chrome).
- **Total coverage:** 97.14% (threshold: 80%).

```text
Name                    Stmts   Miss  Cover   Missing
-----------------------------------------------------
app/__init__.py            31      1    97%   40
app/db.py                   8      0   100%
app/fines.py               19      0   100%
app/models.py              10      0   100%
app/repositories.py        58      0   100%
app/routes_books.py        15      0   100%
app/routes_borrow.py       33      2    94%   45-46
app/routes_members.py      13      0   100%
app/routes_reports.py      15      0   100%
app/service.py             43      4    91%   28, 31, 55, 57
-----------------------------------------------------
TOTAL                     245      7    97%
Required test coverage of 80% reached. Total coverage: 97.14%
======================= 16 passed, 1 deselected in 0.61s =======================
```
