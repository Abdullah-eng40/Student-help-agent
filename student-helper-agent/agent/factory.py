from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from config import MODEL_NAME
from tools import ALL_TOOLS
from agent.prompts import SYSTEM_PROMPT

# In-memory, thread-scoped checkpointing for development.
# Data is lost when this Python process exits.
memory = InMemorySaver()


def create_student_agent():
    """Construct the Student Helper agent."""
    return create_agent(
        model=MODEL_NAME,
        tools=ALL_TOOLS,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=memory,
    )


student_agent = create_student_agent()
