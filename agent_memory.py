from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

SYSTEM_PROMPT = """You are a friendly Agentic AI teacher.
Use the tools for timings, definitions and study hours.
Keep answers short and simple for beginners."""

agent = create_agent(
    model="openai:gpt-5.5",
    tools=[course_schedule, define_term, study_hours],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=InMemorySaver(),
)
