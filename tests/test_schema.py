import pytest

from pm_interview_prep.schema import Category, Company, Framework, Level, Question


def test_level_enum_members():
    assert {l.value for l in Level} == {"APM", "PM", "SENIOR_PM", "GROUP_PM", "DIRECTOR"}


def test_category_enum_members():
    assert {c.value for c in Category} == {
        "behavioral",
        "product_sense",
        "strategy",
        "execution",
        "metrics",
    }


def test_framework_enum_members():
    assert {f.value for f in Framework} == {"STAR", "CIRCLES", "none"}


def test_company_valid_construction():
    company = Company(name="Google", interview_style="Structured analytical rounds.")
    assert company.name == "Google"
    assert "analytical" in company.interview_style


def test_company_rejects_empty_name():
    with pytest.raises(ValueError):
        Company(name="", interview_style="Some notes.")


def test_company_rejects_empty_interview_style():
    with pytest.raises(ValueError):
        Company(name="Google", interview_style="   ")


def test_question_valid_construction():
    q = Question(
        id="q99",
        text="Tell me about a time you shipped under pressure.",
        category=Category.BEHAVIORAL,
        level=Level.PM,
        applicable_companies=["Amazon"],
        framework=Framework.STAR,
    )
    assert q.id == "q99"
    assert q.category is Category.BEHAVIORAL
    assert q.level is Level.PM
    assert q.applicable_companies == ["Amazon"]
    assert q.framework is Framework.STAR


def test_question_default_framework_is_none():
    q = Question(
        id="q100",
        text="How would you prioritize a backlog with two P0s?",
        category=Category.EXECUTION,
        level=Level.PM,
    )
    assert q.framework is Framework.NONE
    assert q.applicable_companies == []


def test_question_rejects_empty_id():
    with pytest.raises(ValueError):
        Question(id="", text="Some question", category=Category.METRICS, level=Level.PM)


def test_question_rejects_empty_text():
    with pytest.raises(ValueError):
        Question(id="q1", text="  ", category=Category.METRICS, level=Level.PM)


def test_question_rejects_non_enum_category():
    with pytest.raises(ValueError):
        Question(id="q1", text="Some question", category="behavioral", level=Level.PM)


def test_question_rejects_non_enum_level():
    with pytest.raises(ValueError):
        Question(id="q1", text="Some question", category=Category.METRICS, level="PM")


def test_question_rejects_non_list_applicable_companies():
    with pytest.raises(ValueError):
        Question(
            id="q1",
            text="Some question",
            category=Category.METRICS,
            level=Level.PM,
            applicable_companies="Amazon",  # should be a list, not a str
        )
