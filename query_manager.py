
import json
from pathlib import Path

from config import (
    SEARCH_QUERIES,
    QUERIES_PER_RUN
)

STATE_FILE = Path(__file__).parent / "query_state.json"


def get_next_queries():

    index = 0

    if STATE_FILE.exists():

        try:

            with open(STATE_FILE, "r") as file:

                data = json.load(file)
                index = data.get("index", 0)

        except (OSError, ValueError):

            index = 0

    total = len(SEARCH_QUERIES)

    queries = []

    for i in range(QUERIES_PER_RUN):

        position = (index + i) % total

        queries.append(
            SEARCH_QUERIES[position]
        )

    next_index = (
        index + QUERIES_PER_RUN
    ) % total

    with open(STATE_FILE, "w") as file:

        json.dump(
            {"index": next_index},
            file
        )

    return queries
