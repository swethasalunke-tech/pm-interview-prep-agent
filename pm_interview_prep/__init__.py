"""pm_interview_prep — Day 1: question bank + company/level schema and filtering.

No live LLM calls happen in this package yet. Everything here is static data
and pure filtering logic. See DESIGN.md and BUILD-SCHEDULE.md for what is
and is not implemented yet.
"""

from pm_interview_prep.schema import Level, Company, Question

__all__ = ["Level", "Company", "Question"]
