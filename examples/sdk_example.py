"""TripAdvisor scraper API: DataGuru Python SDK example.

Runs DataGuru's TripAdvisor APIs and prints the JSON they return:
  - TripAdvisor Attraction Details: $0.0012 per successful request ($1.20 per 1,000)
  - TripAdvisor Attraction Search: $0.0076 per successful request ($7.60 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py tripadvisor-attraction-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def tripadvisor_attraction_details(dg):
    """TripAdvisor Attraction Details: Get a TripAdvisor attraction from its URL, including rating, review count, ranking, awards, description, address and coordinates, contact details, opening hours, suggested duration, recent reviews, tickets and tours, and nearby places."""
    return dg.call(
        "tripadvisor-attraction-details",
        attraction_url="https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html",
    )


def tripadvisor_attraction_search(dg):
    """TripAdvisor Attraction Search: Search TripAdvisor for a destination and get its ranked things to do with traveler ratings, review counts, categories, neighborhoods, ticket prices, descriptions and photos."""
    return dg.call(
        "tripadvisor-attraction-search",
        query="Singapore",
    )


EXAMPLES = {
    "tripadvisor-attraction-details": tripadvisor_attraction_details,
    "tripadvisor-attraction-search": tripadvisor_attraction_search,
}
DEFAULT = ['tripadvisor-attraction-details', 'tripadvisor-attraction-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
