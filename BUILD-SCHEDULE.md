# pm-interview-prep-agent — build schedule

Same discipline as the rest of this profile's repos: no commit describes
work that doesn't exist. Each day below is scoped to something that can
actually be written and tested that day. If a day's real work turns out
smaller or larger than planned, the schedule gets adjusted rather than the
commit message stretched to match a plan.

| Day | Scope | Real deliverable |
|---|---|---|
| 1 | Question bank + company/level schema | `pm_interview_prep/schema.py` (`Level`/`Category`/`Framework` enums, `Company`/`Question` dataclasses with validation), `pm_interview_prep/question_bank.py` (loads `data/questions.json`, defines the 5 `Company` entries, real `filter_questions()`), pytest tests for both, DESIGN.md, this schedule, README |
| 2 | Mock interview / answer critique | `pm_interview_prep/llm_client.py`: an `LLMClient` protocol (single method, e.g. `complete(prompt: str) -> str`) so the critique function is not hardwired to one vendor SDK; a real client implementation behind an API key read from the environment; a `FakeLLMClient` (returns scripted/canned responses) used by the test suite so tests never require network access or an API key — same dependency-injection pattern as this account's weekly-ai-tutor repo. `pm_interview_prep/critique.py` takes a `Question` + candidate answer text + an injected `LLMClient` and returns structured feedback. Tests exercise `critique.py` against `FakeLLMClient` only; no live-API test is claimed done until it's actually run against a real key, and if that happens it will be called out explicitly, not implied |
| 3 | Level-calibration checker | `pm_interview_prep/calibration.py`: heuristic pass (not LLM-dependent) that flags scope/ownership language in an answer that's mismatched with the target `Level` (e.g. org-wide strategy claims against an APM target); tests against known-mismatched and known-matched example answers |
| 4 | Study plan builder | `pm_interview_prep/study_plan.py`: given target level, target company, and a timeframe, sequences questions from the bank, weighted by that company's interview-style notes; tests covering short vs. long timeframes and empty/edge cases |
| 5+ | Hardening + CLI | Once the four feature modules exist and are tested independently, wire a minimal CLI entry point tying them together; edge cases found along the way; README usage section written from an actual run, not invented output |

Rotation note: like the other repos, if a day's real work is smaller than
expected, the surplus doesn't get invented — the commit just reflects what's
actually done, and the next day continues from there.
