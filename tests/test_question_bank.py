import pytest

from pm_interview_prep.question_bank import COMPANIES, QUESTIONS, filter_questions
from pm_interview_prep.schema import Category, Framework, Level, Question


def test_question_bank_loads_and_has_reasonable_size():
    # Day 1 scope calls for a starter bank of roughly 15-20 questions.
    assert 15 <= len(QUESTIONS) <= 25
    assert all(isinstance(q, Question) for q in QUESTIONS)


def test_question_ids_are_unique():
    ids = [q.id for q in QUESTIONS]
    assert len(ids) == len(set(ids))


def test_all_five_companies_present():
    names = {c.name for c in COMPANIES}
    assert names == {"Google", "Meta", "Amazon", "Microsoft", "Stripe"}


def test_all_levels_represented_in_bank():
    levels_present = {q.level for q in QUESTIONS}
    assert levels_present == set(Level)


def test_all_categories_represented_in_bank():
    categories_present = {q.category for q in QUESTIONS}
    assert categories_present == set(Category)


def test_filter_by_level_only():
    results = filter_questions(level=Level.SENIOR_PM)
    assert len(results) > 0
    assert all(q.level == Level.SENIOR_PM for q in results)


def test_filter_by_level_string_case_insensitive():
    results_enum = filter_questions(level=Level.PM)
    results_str = filter_questions(level="pm")
    assert {q.id for q in results_enum} == {q.id for q in results_str}


def test_filter_by_category_only():
    results = filter_questions(category=Category.PRODUCT_SENSE)
    assert len(results) > 0
    assert all(q.category == Category.PRODUCT_SENSE for q in results)


def test_filter_by_category_string():
    results = filter_questions(category="metrics")
    assert len(results) > 0
    assert all(q.category == Category.METRICS for q in results)


def test_filter_by_company_only_includes_generic_and_specific():
    results = filter_questions(company="Amazon")
    assert len(results) > 0
    for q in results:
        # every returned question is either Amazon-specific or generic
        assert q.applicable_companies == [] or "Amazon" in q.applicable_companies


def test_filter_by_company_case_insensitive():
    results_exact = filter_questions(company="Amazon")
    results_lower = filter_questions(company="amazon")
    assert {q.id for q in results_exact} == {q.id for q in results_lower}


def test_filter_by_company_excludes_other_companies_specific_questions():
    results = filter_questions(company="Google")
    google_specific_other_company = [
        q for q in results if q.applicable_companies and "Google" not in q.applicable_companies
    ]
    assert google_specific_other_company == []


def test_filter_by_level_and_company_combined():
    results = filter_questions(level=Level.SENIOR_PM, company="Amazon")
    assert len(results) > 0
    for q in results:
        assert q.level == Level.SENIOR_PM
        assert q.applicable_companies == [] or "Amazon" in q.applicable_companies


def test_filter_by_all_three_filters_combined():
    results = filter_questions(level=Level.PM, category=Category.PRODUCT_SENSE, company="Google")
    for q in results:
        assert q.level == Level.PM
        assert q.category == Category.PRODUCT_SENSE
        assert q.applicable_companies == [] or "Google" in q.applicable_companies


def test_filter_with_no_arguments_returns_full_bank():
    results = filter_questions()
    assert len(results) == len(QUESTIONS)


def test_filter_returns_empty_for_impossible_combination():
    # No APM-level question is tagged specifically for Stripe in this bank,
    # but generic (company-agnostic) APM questions still exist, so combining
    # a level that truly has zero matches for a narrow category proves the
    # empty-result path works.
    results = filter_questions(level=Level.DIRECTOR, category=Category.PRODUCT_SENSE)
    assert results == []


def test_filter_invalid_level_raises():
    with pytest.raises(ValueError):
        filter_questions(level="STAFF_PM")


def test_filter_invalid_category_raises():
    with pytest.raises(ValueError):
        filter_questions(category="whiteboarding")


def test_filter_invalid_company_raises():
    with pytest.raises(ValueError):
        filter_questions(company="Netflix")


def test_filter_accepts_custom_question_list():
    custom = [
        Question(
            id="custom1",
            text="Custom test question",
            category=Category.EXECUTION,
            level=Level.APM,
        )
    ]
    results = filter_questions(level=Level.APM, questions=custom)
    assert len(results) == 1
    assert results[0].id == "custom1"
