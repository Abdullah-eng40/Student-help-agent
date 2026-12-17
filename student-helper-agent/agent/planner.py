from langchain.agents import create_agent

from config import MODEL_NAME
from schemas.study_plan import StudyPlan

planner = create_agent(
    model=MODEL_NAME,
    tools=[],
    system_prompt=(
        "You are an academic study planner. Create realistic, ordered "
        "topic plans. Estimate hours per topic, calculate total_hours "
        "as topics count multiplied by hours_per_topic, and provide one "
        "practical motivational tip. Return the requested structured output."
    ),
    response_format=StudyPlan,
)


def generate_study_plan(subject: str, hours: float = 1.0) -> StudyPlan:
    """Generate a validated study plan for a subject."""
    if not subject.strip():
        raise ValueError("Subject cannot be empty.")
    if hours <= 0:
        raise ValueError("Hours per topic must be greater than zero.")

    result = planner.invoke({
        "messages": [{
            "role": "user",
            "content": (
                f"Create a study plan for: {subject}. "
                f"Allocate approximately {hours} hours per topic."
            ),
        }]
    })
    return result["structured_response"]
