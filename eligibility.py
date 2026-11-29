
import re
from bs4 import BeautifulSoup
from urllib.parse import urlparse


INDIA_LOCATIONS = [
    "india", "rajasthan", "jaipur", "kota",
    "udaipur", "jodhpur", "ajmer", "alwar",
    "bhiwadi", "neemrana", "bhilwara", "sikar",
    "bikaner", "chittorgarh", "pali",
    "delhi", "noida", "gurgaon", "gurugram",
    "faridabad", "ghaziabad", "ahmedabad",
    "gandhinagar", "vadodara", "surat",
    "gujarat", "indore", "bhopal",
    "pune", "mumbai", "nashik", "maharashtra",
    "bangalore", "bengaluru", "karnataka",
    "hyderabad", "telangana", "chennai",
    "coimbatore", "tamil nadu", "kolkata",
    "lucknow", "kanpur", "chandigarh",
    "mohali", "kochi", "kerala", "mysore",
    "visakhapatnam", "bhubaneswar",
    "nagpur", "patna", "goa", "manesar",
    "hosur", "tiruchirappalli"
]


RAJASTHAN_LOCATIONS = [
    "rajasthan", "kota", "udaipur",
    "jodhpur", "ajmer", "alwar",
    "bhiwadi", "neemrana", "bhilwara",
    "sikar", "bikaner", "chittorgarh",
    "pali", "barmer", "jaisalmer",
    "beawar", "kishangarh"
]


ECE_ROLES = [
    "electronics", "electronic", "ece",
    "graduate engineer trainee",
    "graduate engineering trainee",
    "engineer trainee", "engineering trainee",
    "embedded", "firmware", "hardware",
    "vlsi", "semiconductor", "asic",
    "fpga", "rtl", "pcb", "verification",
    "physical design", "chip design",
    "telecom", "rf engineer", "antenna",
    "communication engineer", "network engineer",
    "instrumentation", "automation", "robotics",
    "iot", "plc", "scada", "electrical",
    "testing engineer", "test engineer",
    "quality engineer", "production engineer",
    "maintenance engineer", "service engineer",
    "field engineer", "design engineer",
    "manufacturing engineer",
    "technical support engineer",
    "software engineer", "software developer",
    "python developer", "data analyst",
    "data scientist", "machine learning",
    "ai engineer", "graduate trainee",
    "apprentice", "technical trainee"
]


FRESHER_KEYWORDS = [
    "fresher", "freshers", "fresh graduate",
    "recent graduate", "entry level",
    "entry-level", "graduate trainee",
    "graduate engineer trainee",
    "engineer trainee", "junior",
    "intern", "internship", "apprentice",
    "2027 batch", "2027 graduate",
    "0-1 years", "0 to 1 years",
    "0-2 years", "0 to 2 years",
    "no experience"
]


SENIOR_ROLES = [
    "senior", "principal", "staff engineer",
    "manager", "director", "vice president",
    "team lead", "technical lead",
    "lead engineer", "head of",
    "architect", "chief"
]


UNRELATED_ROLES = [
    "account development representative",
    "sales representative", "account executive",
    "sales executive", "recruiter",
    "hr executive", "human resources",
    "content writer", "graphic designer",
    "customer care", "telecaller",
    "business development executive",
    "digital marketing", "accountant"
]


def contains_keyword(text, keywords):

    for keyword in keywords:

        pattern = (
            r"\b" + re.escape(keyword) + r"\b"
        )

        if re.search(pattern, text, re.IGNORECASE):
            return True

    return False


def get_location_priority(location):

    location = str(location or "").lower()

    if contains_keyword(location, ["jaipur"]):
        return 1

    if contains_keyword(
        location, RAJASTHAN_LOCATIONS
    ):
        return 2

    if contains_keyword(
        location, INDIA_LOCATIONS
    ):
        return 3

    return 99


def check_eligibility(job):

    title = str(job.get("title") or "").lower()

    location = str(
        job.get("location") or ""
    ).lower()

    description = BeautifulSoup(
        str(job.get("description") or ""),
        "html.parser"
    ).get_text(" ", strip=True).lower()

    full_text = title + " " + description

    link = str(job.get("apply_link") or "")

    # Remove invalid and dummy links

    parsed = urlparse(link)

    if (
        parsed.scheme not in ["http", "https"]
        or not parsed.netloc
        or parsed.hostname in [
            "example.com", "www.example.com"
        ]
    ):
        return False, "Invalid application link"

    # Only Indian locations

    priority = get_location_priority(location)

    if priority == 99:
        return False, "India location not confirmed"

    # Remove senior roles

    if contains_keyword(title, SENIOR_ROLES):
        return False, "Senior position"

    # Remove unrelated jobs

    if contains_keyword(title, UNRELATED_ROLES):
        return False, "Unrelated job role"

    # Check ECE and technical roles

    relevant_role = contains_keyword(
        title, ECE_ROLES
    )

    ece_qualification = contains_keyword(
        description,
        [
            "electronics and communication",
            "electronics & communication",
            "electronics engineering",
            "ece",
            "any engineering discipline",
            "any engineering branch"
        ]
    )

    if not relevant_role and not ece_qualification:
        return False, "Not ECE relevant"

    # Check fresher eligibility

    fresher = contains_keyword(
        full_text, FRESHER_KEYWORDS
    )

    experience = re.search(
        r"(\d+)\s*(?:\+|[-–]\s*\d+)?"
        r"\s*years?\s+(?:of\s+)?experience",
        description
    )

    if experience:

        minimum = int(experience.group(1))

        if minimum >= 2:
            return False, "Experienced position"

    if fresher and ece_qualification:
        return True, "Likely ECE Fresher Eligible"

    if fresher:
        return True, "Fresher - Branch Unconfirmed"

    return True, "Eligibility Unconfirmed"


def filter_jobs(jobs):

    eligible_jobs = []
    rejected_jobs = []

    for job in jobs:

        eligible, reason = check_eligibility(job)

        job["eligibility"] = reason

        job["eligibility_reason"] = reason

        job["priority"] = get_location_priority(
            job.get("location")
        )

        if eligible:
            eligible_jobs.append(job)
        else:
            rejected_jobs.append(job)

    # Jaipur first, Rajasthan second,
    # remaining India third

    eligible_jobs.sort(
        key=lambda job: job["priority"]
    )

    return eligible_jobs, rejected_jobs

