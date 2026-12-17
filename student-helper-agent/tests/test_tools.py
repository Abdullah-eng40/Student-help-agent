from tools.academic_tools import course_schedule, define_term, study_hours
from tools.quiz_tools import quiz_question


def test_course_schedule():
    result = course_schedule.invoke({"course": "python"})
    assert "Monday" in result


def test_course_not_found():
    result = course_schedule.invoke({"course": "unknown"})
    assert "not found" in result.lower()


def test_define_term():
    result = define_term.invoke({"term": "agent"})
    assert "LLM" in result


def test_study_hours():
    result = study_hours.invoke({"topics": 5, "hours_per_topic": 1.5})
    assert "7.5" in result


def test_study_hours_rejects_invalid_values():
    assert "greater than zero" in study_hours.invoke(
        {"topics": 0, "hours_per_topic": 1.5}
    )


def test_quiz_question():
    result = quiz_question.invoke({"topic": "python"})
    assert "Question:" in result
    assert "def" in result
