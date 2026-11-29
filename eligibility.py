
import re
from bs4 import BeautifulSoup


ECE_KEYWORDS = [
    "ece",
    "electronics",
    "electrical",
    "embedded",
    "vlsi",
    "semiconductor",
    "hardware",
    "firmware",
    "pcb",
    "telecommunication",
    "telecom",
    "rf engineer",
    "fpga",
    "asic",
    "instrumentation",
    "automation",
    "robotics",
    "iot",
    "graduate engineer",
    "engineering trainee",
    "any engineering branch",
    "any graduate",
    "all branches",
    "b.tech",
    "btech",
    "b.e."
]

FRESHER_KEYWORDS = [
    "fresher",
    "fresh graduate",
    "new graduate",
    "entry level",
    "entry-level",
    "graduate trainee",
    "graduate engineer trainee",
    "trainee",
    "junior",
    "apprentice",
    "intern",
    "2027",
    "no experience",
    "0-1 year",
    "0 to 1 year",
    "0-2 years"
]

SENIOR_KEYWORDS = [
    "senior",
    "principal",
    "staff engineer",
    "lead engineer",
    "engineering manager",
    "director",
    "head of",
    "architect"
]

INDIA_LOCATIONS = [
    "india", "rajasthan", "gujarat",
    "maharashtra", "karnataka", "delhi",
    "haryana", "telangana", "tamil nadu",
    "uttar pradesh", "madhya pradesh",
    "kerala", "punjab", "odisha",
    "west bengal", "andhra pradesh",
    "jaipur", "kota", "udaipur",
    "ahmedabad", "gandhinagar", "surat",
    "vadodara", "indore", "bhopal",
    "gurgaon", "gurugram", "noida",
    "pune", "mumbai", "bangalore",
    "bengaluru", "hyderabad", "chennai",
    "kolkata", "kochi", "mysore",
    "coimbatore", "chandigarh",
    "lucknow", "nagpur", "bhubaneswar"
]

FOREIGN_LOCATIONS = [
    "united states", "usa", "canada",
    "united kingdom", "germany",
    "australia", "singapore", "china",
    "japan", "california", "new york",
    "texas", "london", "san francisco"
]


def contains_keyword(text, keywords):

    return any(
        re.search(
            r"\b" + re.escape(keyword) + r"\b",
            text
        )
        for keyword in keywords
    )


def check_eligibility(job):

    title = str(job.get("title") or "").lower()

    description = BeautifulSoup(
        str(job.get("description") or ""),
        "html.parser"
    ).get_text(" ").lower()

    location = str(
        job.get("location") or ""
    ).lower()

    text = title + " " + description

    ece_match = contains_keyword(
        text, ECE_KEYWORDS
    )

    fresher_match = contains_keyword(
        text, FRESHER_KEYWORDS
    )

    senior_match = contains_keyword(
        title, SENIOR_KEYWORDS
    )

    india_match = contains_keyword(
        location, INDIA_LOCATIONS
    )

    foreign_match = contains_keyword(
        location, FOREIGN_LOCATIONS
    )

    # Exclude clearly foreign locations
    if foreign_match and not india_match:
        return "Not Eligible", "Foreign location"

    # Exclude clearly senior-level roles
    if senior_match and not fresher_match:
        return "Not Eligible", "Senior-level role"

    # Check minimum experience requirements
    experience = re.findall(
        r"(?:minimum|min\.?|at least)\s+"
        r"(\d+)\s*\+?\s*(?:years|year|yrs)",
        text
    )

    if experience and not fresher_match:
        if all(int(year) >= 2 for year in experience):
            return "Not Eligible", "Experience required"

    # Relevant ECE fresher opportunities
    if ece_match and fresher_match and india_match:

        return (
            "Likely Eligible",
            "ECE fresher role in India; verify batch"
        )

    # Keep potentially relevant opportunities
    if ece_match or fresher_match:

        return (
            "Eligibility Unconfirmed",
            "Check branch, batch or location"
        )

    return (
        "Eligibility Unconfirmed",
        "Insufficient eligibility information"
    )


def filter_jobs(jobs):

    eligible_jobs = []
    rejected_jobs = []

    for job in jobs:

        status, reason = check_eligibility(job)

        job["eligibility"] = status
        job["eligibility_reason"] = reason

        if status == "Not Eligible":
            rejected_jobs.append(job)
        else:
            eligible_jobs.append(job)

    return eligible_jobs, rejected_jobs
