from langchain.tools import tool

# Replace these sample values with your institution's actual data.
SCHEDULE = {
    "python": "Monday & Wednesday, 7-9 PM",
    "langchain": "Saturday, 3-6 PM",
    "machine learning": "Tuesday & Thursday, 5-7 PM",
    "deep learning": "Friday, 4-6 PM",
}

GLOSSARY = {
    "agent": "An LLM-powered system that can use tools to perform tasks.",
    "tool": "A function an AI model can call to interact with data or services.",
    "llm": "A Large Language Model trained to understand and generate text.",
    "rag": "Retrieval-Augmented Generation retrieves relevant information before answering.",
    "embedding": "A numerical representation of text or other data.",
    "vector database": "A database designed to store and search vector embeddings.",
    "prompt": "Instructions or input provided to an AI model.",
    "langchain": "A framework for building applications powered by language models.",
}


@tool
def course_schedule(course: str) -> str:
    """Get the class timing for a course, for example 'python' or 'langchain'."""
    return SCHEDULE.get(course.lower().strip(), "Course not found.")


@tool
def define_term(term: str) -> str:
    """Explain an AI or computer-science term in one simple line."""
    return GLOSSARY.get(
        term.lower().strip(),
        "This term is not available in the glossary.",
    )


@tool
def study_hours(topics: int, hours_per_topic: float) -> str:
    """Estimate total study hours from a topic count and hours per topic."""
    if topics <= 0:
        return "Number of topics must be greater than zero."
    if hours_per_topic <= 0:
        return "Hours per topic must be greater than zero."
    total = topics * hours_per_topic
    return f"{total:g} hours in total."
