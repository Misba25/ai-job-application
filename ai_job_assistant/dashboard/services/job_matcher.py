def match_resume_to_jobs():
    """Dummy ranker based on simple keyword match."""
    matched = [{"job_id": 1, "portal": "LinkedIn", "score": 95},
               {"job_id": 2, "portal": "Naukri", "score": 89}]
    return matched
