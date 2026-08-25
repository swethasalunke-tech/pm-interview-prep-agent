# pm-interview-prep-agent — design doc (draft)

## Problem

PM interview prep is scattered across blog posts, paid course PDFs, and
threads on Blind/Reddit that go stale or disappear. This project builds a
small, honest, locally-runnable agent that helps a candidate practice —
starting from a real filterable question bank and, over the following days
of this build, growing into mock-interview practice with critique, a
level-calibration check, and a study plan.

## Full intended scope (5 features)

1. **Question bank generator** — *(Day 1, this drop)*. A structured set of
   practice questions, each tagged with category, level, applicable
   companies, and answer framework, with real filtering logic.
2. **Company interview-format mapper** — *(Day 1, this drop, folded into
   the `Company` dataclass in `pm_interview_prep/schema.py`)*. Each
   supported company carries a short, publicly-documented characterization
   of its interview style (round structure, emphasis) — sourced from the
   kind of general public knowledge found in Glassdoor reviews, Blind
   threads, and interviewing.io/candidate write-ups. This is explicitly
   **not** a claim of leaked questions or insider information, and nothing
   in this repo claims those notes were checked against a live source.
3. **Mock interview / answer critique** — *(not built yet, planned Day 2)*.
   Will take a candidate's written or transcribed answer to a bank question
   and return structured feedback. This requires a real LLM call, so it
   will be built the same way the account's other repos handle this: an
   `LLMClient` protocol injected into the critique function, with a real
   client implementation behind an API key and a `FakeLLMClient` used in
   tests so the test suite never depends on network access or an API key.
4. **Level-calibration checker** — *(not built yet, planned Day 3)*. Given
   an answer and a target level, flag whether the scope/ownership implied
   by the answer matches that level (e.g. an APM answer describing
   org-wide strategy decisions reads as miscalibrated either way).
5. **Study plan builder** — *(not built yet, planned Day 4)*. Given a
   target level, target company, and a timeframe, produce a sequenced plan
   pulling from the question bank and weighting categories appropriately
   for that company's interview-style notes.

## What's actually built as of Day 1

- `pm_interview_prep/schema.py` — `Level`, `Category`, `Framework` enums;
  `Company` and `Question` dataclasses with real `__post_init__`
  validation (rejects empty strings, wrong types, non-enum values).
- `pm_interview_prep/question_bank.py` — loads
  `pm_interview_prep/data/questions.json` (20 authored practice questions)
  into validated `Question` objects, defines the 5 `Company` entries
  (Google, Meta, Amazon, Microsoft, Stripe), and implements
  `filter_questions(level=None, company=None, category=None)` with real
  filtering logic — not a stub, not hardcoded return values.
- `tests/test_schema.py`, `tests/test_question_bank.py` — real pytest
  tests covering enum membership, dataclass validation, filtering by each
  parameter individually and in combination, empty-result cases, and
  invalid-input handling (unknown level/category/company all raise
  `ValueError`).

## Explicitly NOT built yet

- No mock interview / answer critique (item 3 above).
- No level-calibration checker (item 4 above).
- No study plan builder (item 5 above).
- No LLM client of any kind exists in this repo yet — Day 1 is pure data
  and filtering logic. No API key is needed to run anything here, and
  nothing in this codebase has been "tested against a live API" because
  there is no API integration yet.
- No CLI. Day 1 ships as a Python package with tests; a CLI entry point is
  not planned until the features that need interactive input (critique,
  study plan) exist.

## Question bank content — provenance note

The ~20 questions in `pm_interview_prep/data/questions.json` were authored
for this project as illustrative practice prompts, modeled on well-known,
publicly-documented PM interview question *formats* (behavioral/STAR,
product-sense/CIRCLES, strategy, execution, metrics). They are not
represented anywhere in this repo as verbatim real questions asked by any
specific company, and no claim is made that they were sourced from an
insider or a live interview.

## Open questions for later days

- Whether the LLM client for the critique feature should default to a
  specific provider or be pluggable from day one.
- Whether level-calibration should be a separate scored pass over the same
  LLM call as critique, or a fully separate (non-LLM, heuristic) pass —
  leaning toward heuristic first since it doesn't strictly need an LLM.
- Whether the study plan builder needs any new data beyond what
  `question_bank.py` and the `Company` notes already provide, or whether
  it needs its own weighting data file.
