"""Question bank loading and filtering.

Loads the bundled starter question set from data/questions.json and
provides real filtering over level / company / category. No network or
LLM calls happen here — this module is pure data loading and list
filtering.

The ~20 questions in data/questions.json are illustrative practice prompts
authored for this project, modeled on well-known, publicly-documented PM
interview formats (behavioral/STAR, product-sense/CIRCLES, strategy,
execution, metrics). They are not claimed to be verbatim real questions
asked by any of the listed companies.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import List, Optional, Union

from pm_interview_prep.schema import Category, Company, Framework, Level, Question

_DATA_PATH = Path(__file__).parent / "data" / "questions.json"

# The five companies covered in this starter set. `interview_style` is a
# general, publicly-documented characterization of each company's PM
# interview approach (the kind of description found in Glassdoor reviews,
# Blind threads, and interviewing.io/candidate write-ups about interview
# *format and emphasis*) — not a claim of insider or leaked question
# content, and not verified against any live source by this codebase.
COMPANIES: List[Company] = [
    Company(
        name="Google",
        interview_style=(
            "Structured analytical rounds (case-style product/strategy questions) "
            "plus a 'Googleyness' / culture-fit round assessing collaboration and "
            "comfort with ambiguity. Widely described as rubric-driven with "
            "cross-calibrated interviewers."
        ),
    ),
    Company(
        name="Meta",
        interview_style=(
            "Emphasis on execution speed and cross-functional influence; product "
            "sense and execution rounds are weighted heavily, with interviewers "
            "commonly probing for a bias toward shipping and measurable impact."
        ),
    ),
    Company(
        name="Amazon",
        interview_style=(
            "Leadership Principles-driven behavioral rounds are central — most "
            "interviewers map questions directly to specific LPs (e.g. Customer "
            "Obsession, Ownership, Bias for Action) and expect STAR-structured "
            "answers."
        ),
    ),
    Company(
        name="Microsoft",
        interview_style=(
            "Mix of collaborative, less adversarial case discussions and "
            "technical fluency checks for PMs working closely with engineering; "
            "culture questions often probe growth-mindset framing."
        ),
    ),
    Company(
        name="Stripe",
        interview_style=(
            "Strong emphasis on written and analytical clarity, deep technical "
            "fluency expectations for a developer-facing product, and narrow, "
            "detail-heavy product/strategy case rounds."
        ),
    ),
]

_COMPANY_BY_NAME = {c.name.lower(): c for c in COMPANIES}


def _load_questions(path: Path = _DATA_PATH) -> List[Question]:
    """Load and validate the question bank from a questions.json file."""
    with path.open("r", encoding="utf-8") as f:
        raw = json.load(f)

    questions: List[Question] = []
    for item in raw:
        try:
            category = Category(item["category"])
            level = Level(item["level"])
            framework = Framework(item.get("framework", "none"))
        except ValueError as exc:
            raise ValueError(
                f"Invalid question data for id={item.get('id')!r}: {exc}"
            ) from exc

        questions.append(
            Question(
                id=item["id"],
                text=item["text"],
                category=category,
                level=level,
                applicable_companies=list(item.get("applicable_companies", [])),
                framework=framework,
            )
        )
    return questions


QUESTIONS: List[Question] = _load_questions()


def _normalize_level(level: Optional[Union[Level, str]]) -> Optional[Level]:
    if level is None:
        return None
    if isinstance(level, Level):
        return level
    try:
        return Level(str(level).upper())
    except ValueError:
        valid = ", ".join(l.value for l in Level)
        raise ValueError(f"Unknown level {level!r}. Valid levels: {valid}")


def _normalize_category(category: Optional[Union[Category, str]]) -> Optional[Category]:
    if category is None:
        return None
    if isinstance(category, Category):
        return category
    try:
        return Category(str(category).lower())
    except ValueError:
        valid = ", ".join(c.value for c in Category)
        raise ValueError(f"Unknown category {category!r}. Valid categories: {valid}")


def _normalize_company(company: Optional[str]) -> Optional[str]:
    if company is None:
        return None
    match = _COMPANY_BY_NAME.get(company.strip().lower())
    if match is None:
        known = ", ".join(c.name for c in COMPANIES)
        raise ValueError(f"Unknown company {company!r}. Known companies: {known}")
    return match.name


def filter_questions(
    level: Optional[Union[Level, str]] = None,
    company: Optional[str] = None,
    category: Optional[Union[Category, str]] = None,
    questions: Optional[List[Question]] = None,
) -> List[Question]:
    """Filter the question bank by level, company, and/or category.

    - `level` and `category` accept either the corresponding enum or its
      string value (case-insensitive) and raise ValueError if unrecognized.
    - `company` accepts a company name (case-insensitive, must match one of
      the names in COMPANIES) and raises ValueError if unrecognized.
      A question whose `applicable_companies` list is empty is treated as
      company-agnostic and matches any company filter.
    - Passing no filters returns the full bank.
    - `questions` lets callers filter a custom list instead of the bundled
      bank (used by tests); defaults to the module-level QUESTIONS.
    """
    pool = QUESTIONS if questions is None else questions

    norm_level = _normalize_level(level)
    norm_category = _normalize_category(category)
    norm_company = _normalize_company(company)

    result: List[Question] = []
    for q in pool:
        if norm_level is not None and q.level != norm_level:
            continue
        if norm_category is not None and q.category != norm_category:
            continue
        if norm_company is not None:
            companies_lower = [c.lower() for c in q.applicable_companies]
            if companies_lower and norm_company.lower() not in companies_lower:
                continue
        result.append(q)
    return result
