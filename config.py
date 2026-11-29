
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(
    Path(__file__).parent / ".env"
)

RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")

COUNTRY = "in"
DATE_POSTED = "week"

SEARCH_QUERIES = [

    # General ECE Jobs
    "ECE fresher jobs",
    "Electronics engineer fresher",
    "BTech ECE fresher hiring",
    "Electronics 2027 batch hiring",
    "Graduate Engineer Trainee Electronics",
    "Electronics off campus drive 2027",

    # Semiconductor Jobs
    "VLSI engineer fresher",
    "Semiconductor engineer fresher",
    "ASIC design fresher",
    "FPGA engineer fresher",
    "Physical design engineer fresher",
    "Verification engineer fresher",

    # Embedded and Hardware
    "Embedded systems engineer fresher",
    "Firmware engineer fresher",
    "Hardware engineer fresher",
    "PCB design engineer fresher",
    "IoT engineer fresher",

    # Manufacturing
    "Electronics production engineer fresher",
    "Electronics quality engineer fresher",
    "Electronics testing engineer fresher",
    "Electronics maintenance engineer fresher",

    # Telecom
    "Telecommunication engineer fresher",
    "RF engineer fresher",
    "Network engineer fresher",
    "Satellite communication fresher",

    # Automation and EV
    "Automation engineer fresher",
    "Instrumentation engineer fresher",
    "Robotics engineer fresher",
    "EV electronics engineer fresher",
    "PLC SCADA fresher",

    # Startups
    "Electronics startup fresher hiring",
    "Hardware startup fresher hiring",
    "Semiconductor startup fresher hiring",
    "Embedded startup fresher hiring",

    # Other opportunities
    "Engineering apprenticeship electronics",
    "Electronics internship PPO 2027",
    "Engineering graduate hiring 2027",
    "Any engineering branch fresher jobs",
    "Software engineer ECE fresher",
    "BTech 2027 off campus hiring"

]

# Number of API queries per execution
QUERIES_PER_RUN = 2

