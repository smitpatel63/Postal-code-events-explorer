import os
import requests
from dotenv import load_dotenv

from app.services.ai_service import generate_why_attend

load_dotenv()

API_KEY = os.getenv("TICKETMASTER_API_KEY")


def fetch_events(latitude, longitude):

    url = "https://app.ticketmaster.com/discovery/v2/events.json"

    params = {
        "apikey": API_KEY,
        "latlong": f"{latitude},{longitude}",
        "radius": 25,
        "unit": "miles",
        "size": 20
    }

    response = requests.get(url, params=params)

    return response.json()


def parse_events(data):

    events = []

    for event in data.get("_embedded", {}).get("events", []):

        venue = (
            event.get("_embedded", {})
            .get("venues", [{}])[0]
        )

        events.append({

    "title": event.get("name"),

    "date":
        event.get("dates", {})
        .get("start", {})
        .get("localDate"),

    "time":
        event.get("dates", {})
        .get("start", {})
        .get("localTime"),

    "venue":
        venue.get("name"),

    "city":
        venue.get("city", {})
        .get("name"),

    "state":
        venue.get("state", {})
        .get("stateCode"),

    "classification":
        event.get(
            "classifications",
            [{}]
        )[0].get(
            "segment",
            {}
        ).get(
            "name",
            "Other"
        ),

    "why_attend":
        generate_why_attend(
            event.get("name")
        ),

    "url":
        event.get("url"),

    "description":
        event.get("info")
        or event.get("pleaseNote")
        or "No description available"
})
    

    return events