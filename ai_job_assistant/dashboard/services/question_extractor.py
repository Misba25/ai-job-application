def extract_from_jobs(jobs):
    """Extract dummy screening questions."""
    questions = []
    for job in jobs:
        questions.append({"job_id": id(job), "question": "Do you have experience with Python?"})
    return questions
