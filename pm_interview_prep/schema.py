"""Data model for PM interview prep content.

Level, Category, and Framework are closed enums; Company and Question are
lightweight validated dataclasses. Nothing in this module makes a network
call or an LLM call — it is pure data definition plus light validation in
__post_init__.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import List


class Level(str, Enum):
    """Career levels this prep material is calibrated against."""

    APM = "APM"
    PM = "PM"
    SENIOR_PM = "SENIOR_PM"
    GROUP_PM = "GROUP_PM"
    DIRECTOR = "DIRECTOR"


class Category(str, Enum):
    """Question categories used to filter the question bank."""

    BEHAVIORAL = "behavioral"
    PRODUCT_SENSE = "product_sense"
    STRATEGY = "strategy"
    EXECUTION = "execution"
    METRICS = "metrics"


class Framework(str, Enum):
    """Answer framework a question is best practiced with."""

    STAR = "STAR"
    CIRCLES = "CIRCLES"
    NONE = "none"


@dataclass(frozen=True)
class Company:
    """A target company and a short, publicly-documented characterization
    of its interview style.

    `interview_style` is a general characterization drawn from widely
    available public sources (Glassdoor reviews, Blind threads,
    interviewing.io write-ups, candidate blog posts) about the *shape* of
    that company's PM interview loop — round structure, emphasis, general
    tone. It is not, and must never be represented as, a leaked or verbatim
    real question set, and it is not claimed to be verified against any
    live source by this codebase.
    """

    name: str
    interview_style: str

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Company.name must be a non-empty string")
        if not self.interview_style or not self.interview_style.strip():
            raise ValueError("Company.interview_style must be a non-empty string")


@dataclass(frozen=True)
class Question:
    """A single practice question in the question bank.

    `applicable_companies` is a list of company names this question is
    especially relevant for. An empty list means the question is generic
    and applies regardless of target company — see
    `question_bank.filter_questions` for how that's used in filtering.
    """

    id: str
    text: str
    category: Category
    level: Level
    applicable_companies: List[str] = field(default_factory=list)
    framework: Framework = Framework.NONE

    def __post_init__(self) -> None:
        if not self.id or not self.id.strip():
            raise ValueError("Question.id must be a non-empty string")
        if not self.text or not self.text.strip():
            raise ValueError("Question.text must be a non-empty string")
        if not isinstance(self.category, Category):
            raise ValueError(f"Question.category must be a Category, got {self.category!r}")
        if not isinstance(self.level, Level):
            raise ValueError(f"Question.level must be a Level, got {self.level!r}")
        if not isinstance(self.framework, Framework):
            raise ValueError(f"Question.framework must be a Framework, got {self.framework!r}")
        if not isinstance(self.applicable_companies, list):
            raise ValueError("Question.applicable_companies must be a list")
