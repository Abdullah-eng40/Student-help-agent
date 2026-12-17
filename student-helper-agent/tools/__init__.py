from .academic_tools import course_schedule, define_term, study_hours
from .quiz_tools import quiz_question

ALL_TOOLS = [
    course_schedule,
    define_term,
    study_hours,
    quiz_question,
]

__all__ = [
    "course_schedule",
    "define_term",
    "study_hours",
    "quiz_question",
    "ALL_TOOLS",
]
