def apply_to_jobs(jobs):
    """Simulate job applications."""
    results = []
    for j in jobs:
        results.append({"job_id": j["job_id"], "portal": j["portal"], "status": "submitted"})
    return results
