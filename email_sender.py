
import os
import smtplib
import ssl

from pathlib import Path
from html import escape
from email.message import EmailMessage
from dotenv import load_dotenv
from urllib.parse import urlparse

# Load environment variables

load_dotenv(
    Path(__file__).parent / ".env"
)

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")


def send_job_email(jobs):

    if not jobs:
        print("No new jobs to send.")
        return False

    if not all([
        SENDER_EMAIL,
        GMAIL_APP_PASSWORD,
        RECEIVER_EMAIL
    ]):
        print("Gmail credentials missing.")
        return False

    # Remove invalid and dummy links

    valid_jobs = []

    for job in jobs:

        link = str(job.get("apply_link") or "")
        parsed = urlparse(link)

        if (
            parsed.scheme in ["http", "https"]
            and parsed.hostname
            and parsed.hostname not in [
                "example.com",
                "www.example.com"
            ]
        ):
            valid_jobs.append(job)

    if not valid_jobs:
        print("No valid job links found.")
        return False

    # Sort according to location priority

    valid_jobs.sort(
        key=lambda job: job.get("priority", 99)
    )

    jaipur_count = sum(
        job.get("priority") == 1
        for job in valid_jobs
    )

    rajasthan_count = sum(
        job.get("priority") == 2
        for job in valid_jobs
    )

    india_count = sum(
        job.get("priority") == 3
        for job in valid_jobs
    )

    total_jobs = len(valid_jobs)

    message = EmailMessage()

    message["Subject"] = (
        f"ECE Job Radar 2027 | "
        f"{total_jobs} New Jobs | "
        f"Jaipur: {jaipur_count} | "
        f"Rajasthan: {rajasthan_count}"
    )

    message["From"] = SENDER_EMAIL
    message["To"] = RECEIVER_EMAIL

    plain_text = (
        "ECE JOB RADAR 2027\n\n"
        f"Total Jobs: {total_jobs}\n"
        f"Jaipur: {jaipur_count}\n"
        f"Other Rajasthan: {rajasthan_count}\n"
        f"Rest of India: {india_count}\n\n"
    )

    html_content = f"""
    <html>

    <body style="
        font-family:Arial,sans-serif;
        background:#f1f5f9;
        padding:15px;
        color:#1e293b;
    ">

    <div style="
        background:#123458;
        color:white;
        padding:25px;
        border-radius:12px;
        text-align:center;
    ">

        <h1>ECE JOB RADAR 2027</h1>

        <p>
            India Fresher Job Alerts
        </p>

        <p>
            Electronics | GET | Embedded |
            VLSI | Telecom | IT
        </p>

    </div>

    <div style="
        background:white;
        padding:20px;
        margin-top:15px;
        border-radius:12px;
        border:1px solid #ddd;
    ">

        <h2>Job Search Summary</h2>

        <p>
            <b>Total New Jobs:</b> {total_jobs}
        </p>

        <p>
            <b>Jaipur:</b> {jaipur_count}
        </p>

        <p>
            <b>Other Rajasthan:</b> {rajasthan_count}
        </p>

        <p>
            <b>Rest of India:</b> {india_count}
        </p>

    </div>
    """

    previous_priority = None

    for i, job in enumerate(valid_jobs, start=1):

        title = escape(str(
            job.get("title") or "Not available"
        ))

        company = escape(str(
            job.get("company") or "Not available"
        ))

        location = escape(str(
            job.get("location") or "Not available"
        ))

        eligibility = escape(str(
            job.get("eligibility") or "Unconfirmed"
        ))

        source = escape(str(
            job.get("source") or "Not available"
        ))

        posted_date = escape(str(
            job.get("posted_date") or "Not available"
        ))

        employment_type = escape(str(
            job.get("employment_type") or "Not specified"
        ))

        raw_link = str(job.get("apply_link") or "")

        link = escape(raw_link, quote=True)

        priority = job.get("priority", 99)

        # Location priority

        if priority == 1:

            priority_text = "JAIPUR"
            priority_color = "#15803d"

        elif priority == 2:

            priority_text = "RAJASTHAN"
            priority_color = "#b45309"

        elif priority == 3:

            priority_text = "REST OF INDIA"
            priority_color = "#1d4ed8"

        else:

            priority_text = "LOCATION UNCONFIRMED"
            priority_color = "#64748b"

        # Separate location sections

        if priority != previous_priority:

            html_content += f"""

            <h2 style="
                background:{priority_color};
                color:white;
                padding:15px;
                border-radius:8px;
                margin-top:25px;
            ">

                {priority_text} JOBS

            </h2>

            """

            previous_priority = priority

        # Plain text email

        plain_text += (
            f"{i}. {job.get('title')}\n"
            f"Company: {job.get('company')}\n"
            f"Hiring For: {job.get('title')}\n"
            f"Location: {job.get('location')}\n"
            f"Priority: {priority_text}\n"
            f"Eligibility: {job.get('eligibility')}\n"
            f"Job Type: {job.get('employment_type')}\n"
            f"Posted Date: {job.get('posted_date')}\n"
            f"Source: {job.get('source')}\n"
            f"Apply Link: {raw_link}\n\n"
        )

        # HTML job card

        html_content += f"""

        <div style="
            background:white;
            padding:20px;
            margin-top:15px;
            margin-bottom:15px;
            border:1px solid #ddd;
            border-radius:12px;
        ">

            <span style="
                background:{priority_color};
                color:white;
                padding:6px 12px;
                border-radius:5px;
                font-size:12px;
            ">

                {priority_text}

            </span>

            <h2 style="color:#123458;">

                {i}. {title}

            </h2>

            <p>
                <b>Company:</b> {company}
            </p>

            <p>
                <b>Hiring For:</b> {title}
            </p>

            <p>
                <b>Location:</b> {location}
            </p>

            <p>
                <b>Eligibility:</b> {eligibility}
            </p>

            <p>
                <b>Job Type:</b> {employment_type}
            </p>

            <p>
                <b>Posted Date:</b> {posted_date}
            </p>

            <p>
                <b>Source:</b> {source}
            </p>

            <a href="{link}" style="
                background:#198754;
                color:white;
                padding:13px 25px;
                text-decoration:none;
                display:inline-block;
                border-radius:6px;
                font-weight:bold;
            ">

                Apply Now

            </a>

        </div>

        """

    html_content += """

    <div style="
        background:#123458;
        color:white;
        padding:20px;
        border-radius:10px;
        text-align:center;
    ">

        <h3>ECE JOB RADAR 2027</h3>

        <p>
            Automated Job Alert System
        </p>

        <p>
            Verify qualification, passing batch,
            experience and application deadline
            on the official job page.
        </p>

    </div>

    </body>
    </html>

    """

    message.set_content(plain_text)

    message.add_alternative(
        html_content,
        subtype="html"
    )

    # Send email

    try:

        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465,
            context=context,
            timeout=30
        ) as server:

            server.login(
                SENDER_EMAIL,
                GMAIL_APP_PASSWORD.replace(" ", "")
            )

            server.send_message(message)

        print("=" * 50)
        print("Job alert email sent successfully!")
        print(f"Total Jobs: {total_jobs}")
        print(f"Jaipur Jobs: {jaipur_count}")
        print(f"Rajasthan Jobs: {rajasthan_count}")
        print(f"Other India Jobs: {india_count}")
        print("=" * 50)

        return True

    except Exception as e:

        print("Email sending failed:", e)

        return False

