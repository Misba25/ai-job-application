from datetime import datetime, timedelta

def fetch_jobs():
    """Fake scraper for example purposes."""
    today = datetime.now().date()
    jobs = [
        {"portal": "LinkedIn", "post_date": today},
        {"portal": "Naukri", "post_date": today - timedelta(days=1)},
    ]
    return [j for j in jobs if (today - j["post_date"]).days <= 1]
