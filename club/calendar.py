"""Joins events/data.py and club/data.py into one dated list for the calendar."""

from django.urls import reverse

from events.data import EVENTS

from . import data


def entries():
    items = [
        {
            "date": event["date"],
            "time": event["time"],
            "kind": "Event",
            "title": event["title"],
            "venue": event["venue"],
            "text": event["summary"],
            "url": reverse("events:detail", args=[event["slug"]]),
        }
        for event in EVENTS
    ]
    items += [{**item, "url": item.get("url", "")} for item in data.CALENDAR]
    return sorted(items, key=lambda item: item["date"])
