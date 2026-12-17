from langchain.tools import tool

QUIZ_DATABASE = {
    "python": {
        "question": "Which keyword defines a function in Python?",
        "options": ["A. class", "B. def", "C. function", "D. return"],
        "answer": "B",
    },
    "langchain": {
        "question": "What is LangChain primarily used for?",
        "options": [
            "A. Game development",
            "B. Operating systems",
            "C. Building LLM applications",
            "D. Image editing",
        ],
        "answer": "C",
    },
    "machine learning": {
        "question": "Which technique learns patterns from data?",
        "options": [
            "A. Machine Learning",
            "B. HTML",
            "C. CSS",
            "D. Networking",
        ],
        "answer": "A",
    },
}


@tool
def quiz_question(topic: str) -> str:
    """Get a sample multiple-choice practice question for a supported topic."""
    quiz = QUIZ_DATABASE.get(topic.lower().strip())
    if not quiz:
        return "No quiz questions are available for this topic."

    options = "\n".join(quiz["options"])
    # Deliberately withhold the answer; answer-checking can be added as a tool.
    return (
        f"Question: {quiz['question']}\n\n{options}\n\n"
        "Ask the student to choose an answer. Do not reveal the answer yet."
    )
