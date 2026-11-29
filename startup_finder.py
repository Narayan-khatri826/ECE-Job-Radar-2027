
import requests

# Initial company board identifiers
GREENHOUSE_COMPANIES = [
    "nvidia",
    "samsara",
    "anduril",
    "formlabs",
    "astranis"
]

LEVER_COMPANIES = [
    "appliedintuition",
    "skydio",
    "lightmatter",
    "cerebras"
]


def fetch_greenhouse_jobs(company):

    url = (
        f"https://boards-api.greenhouse.io/"
        f"v1/boards/{company}/jobs"
    )

    jobs = []

    try:
        response = requests.get(
            url,
            params={"content": "true"},
            timeout=20
        )

        response.raise_for_status()

        for job in response.json().get("jobs", []):

            jobs.append({
                "job_id": f"gh_{company}_{job['id']}",
                "title": job.get("title"),
                "company": company,
                "location": job.get(
                    "location", {}
                ).get("name"),
                "apply_link": job.get("absolute_url"),
                "description": job.get("content", ""),
                "posted_date": None,
                "source": "Greenhouse",
                "employment_type": None
            })

    except requests.RequestException as e:
        print(f"Greenhouse {company}: {e}")

    return jobs


def fetch_lever_jobs(company):

    url = f"https://api.lever.co/v0/postings/{company}"

    jobs = []

    try:
        response = requests.get(
            url,
            params={"mode": "json"},
            timeout=20
        )

        response.raise_for_status()

        for job in response.json():

            jobs.append({
                "job_id": f"lever_{company}_{job['id']}",
                "title": job.get("text"),
                "company": company,
                "location": job.get(
                    "categories", {}
                ).get("location"),
                "apply_link": job.get("applyUrl")
                    or job.get("hostedUrl"),
                "description": job.get(
                    "descriptionPlain", ""
                ),
                "posted_date": None,
                "source": "Lever",
                "employment_type": job.get(
                    "categories", {}
                ).get("commitment")
            })

    except requests.RequestException as e:
        print(f"Lever {company}: {e}")

    return jobs


def search_startup_jobs():

    all_jobs = []

    for company in GREENHOUSE_COMPANIES:

        print(f"Searching Greenhouse: {company}")

        all_jobs.extend(
            fetch_greenhouse_jobs(company)
        )

    for company in LEVER_COMPANIES:

        print(f"Searching Lever: {company}")

        all_jobs.extend(
            fetch_lever_jobs(company)
        )

    return all_jobs
