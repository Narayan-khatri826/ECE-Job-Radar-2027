
import requests
from config import RAPIDAPI_KEY, COUNTRY, DATE_POSTED


def search_jobs(query):

    url = "https://jsearch.p.rapidapi.com/search"

    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY,
        "x-rapidapi-host": "jsearch.p.rapidapi.com"
    }

    params = {
        "query": f"{query} in India",
        "num_pages": "1",
        "country": COUNTRY,
        "language": "en",
        "date_posted": DATE_POSTED
    }

    if not RAPIDAPI_KEY:
        print("API key not found!")
        return []

    try:

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        print("API Status Code:", response.status_code)

        response.raise_for_status()

        result = response.json()

        # Support v5 and older response structures
        data = result.get("data", {})

        if isinstance(data, dict):
            raw_jobs = data.get("jobs", [])
        elif isinstance(data, list):
            raw_jobs = data
        else:
            raw_jobs = []

        jobs = []

        for job in raw_jobs:

            jobs.append({
                "job_id": job.get("job_id"),
                "title": job.get("job_title"),
                "company": job.get("employer_name"),
                "location": job.get("job_location")
                    or job.get("job_city"),
                "apply_link": job.get("job_apply_link"),
                "description": job.get("job_description"),
                "posted_date": job.get(
                    "job_posted_at_datetime_utc"
                ),
                "source": job.get("job_publisher"),
                "employment_type": job.get(
                    "job_employment_type"
                )
            })

        return jobs

    except requests.RequestException as e:

        print("API Error:", e)
        return []
