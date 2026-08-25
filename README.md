# pm-interview-prep-agent

An agent that generates PM (product manager) interview prep material,
filterable by career level and target company. This is a multi-day,
incremental build — see `BUILD-SCHEDULE.md` for the day-by-day plan and
`DESIGN.md` for full intended scope.

## Status: Day 1

What's implemented right now:

- `pm_interview_prep/schema.py` — `Level`, `Category`, `Framework` enums
  and validated `Company` / `Question` dataclasses.
- `pm_interview_prep/question_bank.py` — loads a starter bank of 20
  authored practice questions from `pm_interview_prep/data/questions.json`,
  defines 5 companies (Google, Meta, Amazon, Microsoft, Stripe) each with a
  short, publicly-documented characterization of their interview style, and
  implements `filter_questions(level=None, company=None, category=None)`
  with real filtering logic.
- `tests/test_schema.py`, `tests/test_question_bank.py` — pytest tests
  covering dataclass validation and every filtering path (single filter,
  combined filters, empty results, invalid input).

**No live LLM/API calls are made anywhere in this repo yet.** Day 1 is pure
data and filtering logic — no API key is required to run anything here.
The mock-interview critique feature (planned Day 2) will be the first part
of this project to call an LLM, and it will use dependency injection (an
`LLMClient` protocol + a `FakeLLMClient` for tests) so the test suite still
never needs network access — see `BUILD-SCHEDULE.md`.

**Provenance note on question content:** the questions in
`data/questions.json` were authored for this project as illustrative
practice prompts, modeled on well-known, publicly-documented PM interview
formats (behavioral/STAR, product-sense/CIRCLES, strategy, execution,
metrics). They are not represented as verbatim real questions asked by any
company. The `Company.interview_style` notes are general characterizations
drawn from the kind of public information found in Glassdoor/Blind/
interviewing.io write-ups about interview *format and emphasis* — not
claimed as insider information or leaked content, and not verified against
any live source by this codebase.

## Install

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
python3 -m pytest tests/ -v
```

As of this commit, running that command produces 33 passed, 0 failed (all
tests in `tests/test_schema.py` and `tests/test_question_bank.py`), no
network access required.

## Usage

```python
from pm_interview_prep.question_bank import filter_questions
from pm_interview_prep.schema import Level, Category

# All Senior PM questions
senior_pm_questions = filter_questions(level=Level.SENIOR_PM)

# All Amazon-tagged or generic questions at PM level
amazon_pm_questions = filter_questions(level=Level.PM, company="Amazon")

# Combine level, company, and category
results = filter_questions(
    level=Level.PM,
    category=Category.PRODUCT_SENSE,
    company="Google",
)
```

`filter_questions` raises `ValueError` for an unrecognized level, category,
or company rather than silently returning an empty list, so a typo in a
filter argument fails loudly instead of looking like "no matches."

## What's not built yet

Mock-interview answer critique, level-calibration checking, and the study
plan builder are not implemented — see `DESIGN.md` for the full 5-feature
scope and which pieces are still ahead.
