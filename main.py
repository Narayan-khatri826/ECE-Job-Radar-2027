
import time

from job_search import search_jobs
from startup_finder import search_startup_jobs
from eligibility import filter_jobs
from email_sender import send_job_email
from query_manager import get_next_queries

from database import (
    initialize_database,
    get_new_jobs,
    mark_jobs_as_sent,
    get_total_saved_jobs
)


def main():

    print("=" * 65)
    print("          ECE JOB RADAR 2027")
    print("=" * 65)

    initialize_database()

    all_jobs = []

    queries = get_next_queries()

    print("\nSelected Search Queries:")

    for query in queries:

        print("-", query)

    # Search multiple job categories

    for query in queries:

        print(f"\nSearching: {query}")

        jobs = search_jobs(query)

        print(f"Jobs Found: {len(jobs)}")

        all_jobs.extend(jobs)

        time.sleep(2)

    # Search company career portals

    print("\nSearching startup career portals...")

    startup_jobs = search_startup_jobs()

    all_jobs.extend(startup_jobs)

    # Eligibility filtering

    eligible_jobs, rejected_jobs = filter_jobs(
        all_jobs
    )

    # Duplicate removal

    new_jobs = get_new_jobs(eligible_jobs)

    print("\n" + "=" * 65)
    print("JOB SEARCH SUMMARY")
    print("=" * 65)

    print(f"Queries Executed : {len(queries)}")
    print(f"Total Jobs       : {len(all_jobs)}")
    print(f"Eligible Jobs    : {len(eligible_jobs)}")
    print(f"Rejected Jobs    : {len(rejected_jobs)}")
    print(f"New Jobs         : {len(new_jobs)}")
    print(f"Previously Sent  : {get_total_saved_jobs()}")

    if not new_jobs:

        print("\nNo new jobs found!")
        return

    for i, job in enumerate(new_jobs, start=1):

        print("\n" + "-" * 65)

        print(f"Job Number  : {i}")
        print(f"Role        : {job['title']}")
        print(f"Company     : {job['company']}")
        print(f"Location    : {job['location']}")
        print(f"Eligibility : {job['eligibility']}")
        print(f"Apply Link  : {job['apply_link']}")

    print("\nSending job alert email...")

    success = send_job_email(new_jobs)

    if success:

        mark_jobs_as_sent(new_jobs)

        print("Jobs saved successfully!")

    else:

        print("Email failed. Jobs not marked as sent.")

    print("\nProcess Completed!")


if __name__ == "__main__":
    main()




