
from email_sender import send_job_email

test_jobs = [
    {
        "title": "Electronics Engineer - TEST",
        "company": "Demo Electronics",
        "location": "Jaipur, India",
        "eligibility": "Test Email Only",
        "posted_date": "Demo",
        "source": "ECE Job Radar Test",
        "apply_link": "https://example.com"
    }
]

send_job_email(test_jobs)
