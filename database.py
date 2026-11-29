
import sqlite3
import hashlib
from urllib.parse import urlsplit, urlunsplit
from pathlib import Path


DB_NAME = Path(__file__).parent / "jobs.db"


def initialize_database():

    with sqlite3.connect(DB_NAME) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                job_key TEXT PRIMARY KEY,
                title TEXT,
                company TEXT,
                location TEXT,
                apply_link TEXT,
                source TEXT,
                sent_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

    print("Database initialized successfully!")


def generate_job_key(job):

    link = str(job.get("apply_link") or "").strip()

    if link:
        parts = urlsplit(link)

        normalized_link = urlunsplit((
            parts.scheme.lower(),
            parts.netloc.lower(),
            parts.path.rstrip("/"),
            parts.query,
            ""
        ))

        unique_text = normalized_link

    else:
        unique_text = str(
            job.get("source") or ""
        ) + "|" + str(job.get("job_id") or "")

    return hashlib.sha256(
        unique_text.encode("utf-8")
    ).hexdigest()


def get_new_jobs(jobs):

    new_jobs = []
    seen = set()

    with sqlite3.connect(DB_NAME) as conn:

        for job in jobs:

            if not job.get("apply_link"):
                continue

            job_key = generate_job_key(job)

            if job_key in seen:
                continue

            result = conn.execute(
                "SELECT 1 FROM jobs WHERE job_key = ?",
                (job_key,)
            ).fetchone()

            if result is None:

                job["job_key"] = job_key

                new_jobs.append(job)
                seen.add(job_key)

    return new_jobs


def mark_jobs_as_sent(jobs):

    with sqlite3.connect(DB_NAME) as conn:

        for job in jobs:

            conn.execute("""
                INSERT OR IGNORE INTO jobs (
                    job_key,
                    title,
                    company,
                    location,
                    apply_link,
                    source
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                generate_job_key(job),
                job.get("title"),
                job.get("company"),
                job.get("location"),
                job.get("apply_link"),
                job.get("source")
            ))


def get_total_saved_jobs():

    with sqlite3.connect(DB_NAME) as conn:

        result = conn.execute(
            "SELECT COUNT(*) FROM jobs"
        ).fetchone()

    return result[0]
