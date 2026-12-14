# Sports Event Nomination (Python)

CI/CD practice project. 2 code files, 2 test files, 27 tests.

Players are nominated for an event (cricket, football, badminton, athletics).
Rules: valid name, known event, age 10 to 60 (junior 10-17, senior 18-35,
veteran 36-60), no duplicate nomination, max 3 players per event.

| File | Job |
|---|---|
| eligibility.py | Checks name, event and age category |
| nominations.py | NominationBoard: nominate, withdraw, list, count |
| test_eligibility.py, test_nominations.py | The tests |

## Run locally

    python -m venv venv
    source venv/bin/activate        (Git Bash on Windows: source venv/Scripts/activate)
    pip install -r requirements.txt
    flake8 --exclude=venv .
    pytest -v --cov=eligibility --cov=nominations --cov-fail-under=80

## Changes to the pipeline

- Test step: `pytest -v --cov=eligibility --cov=nominations --cov-fail-under=80`
- Build job: `cp eligibility.py nominations.py dist/`
- No Docker job. deploy-staging and release use `needs: build`.

## Break-it labs

| Change | Fails at |
|---|---|
| Add an unused import to nominations.py | Lint |
| Change MAX_PER_EVENT to 5 | Test (event full test) |
| Change `18 <= age` to `20 <= age` in get_category | Test |
| Delete test_nominations.py | Test (coverage under 80%) |

## Homework

1. Add a new event, "kabaddi", and a test for it.
2. Add a `gender` field (male / female / mixed) and validate it.
3. Add `list_by_category(category)` with tests.
