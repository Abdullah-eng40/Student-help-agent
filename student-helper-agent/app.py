from agent.factory import student_agent
from agent.planner import generate_study_plan


def ask_student(question: str, thread_id: str = "student-1") -> str:
    """Send a message to the agent within a persistent conversation thread."""
    config = {"configurable": {"thread_id": thread_id}}
    response = student_agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config=config,
    )
    return response["messages"][-1].content


def chat() -> None:
    print("\n================================")
    print("       STUDENT HELPER AGENT")
    print("================================")
    print("Ask me about courses, AI concepts, study time, or quizzes.")
    print("Commands: /plan <subject> [hours-per-topic], /exit\n")

    thread_id = input("Conversation ID [student-1]: ").strip() or "student-1"

    while True:
        question = input("You: ").strip()
        if question.lower() in {"/exit", "exit", "quit"}:
            print("Agent: Keep learning. Goodbye!")
            break
        if not question:
            continue

        if question.startswith("/plan "):
            parts = question[len("/plan "):].rsplit(" ", 1)
            subject = parts[0].strip()
            hours = 1.0
            if len(parts) == 2:
                try:
                    hours = float(parts[1])
                except ValueError:
                    print("Please provide a numeric hours-per-topic value.")
                    continue
            try:
                plan = generate_study_plan(subject, hours)
                print("\nStudy plan")
                print("Topics:", plan.topics)
                print("Hours per topic:", plan.hours_per_topic)
                print("Total hours:", plan.total_hours)
                print("Tip:", plan.tip, "\n")
            except Exception as exc:
                print(f"Planner error: {exc}\n")
            continue

        try:
            print(f"\nStudent Helper: {ask_student(question, thread_id)}\n")
        except Exception as exc:
            print(f"Agent error: {exc}\n")


if __name__ == "__main__":
    chat()
