def generate_all(questions):
    """Generate AI answers."""
    answers = []
    for q in questions:
        ans = "Yes, I have relevant experience." if "experience" in q["question"].lower() else "N/A"
        answers.append({"question_id": q["job_id"], "answer": ans})
    return answers
