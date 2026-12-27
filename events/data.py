"""
Club events. Each one appears on the Events page and on the home calendar.

To add an event:
  1. Add an entry to EVENTS.
  2. Write its description in templates/events/details/<slug>.html.
  3. Put its photographs in static/images/events/ and list them in "gallery".
"""

from datetime import date

# All of these are placeholders.
EVENTS = [
    {
        "slug": "placeholder-open-mic",
        "title": "Membership drive opening",
        "date": date(2027, 1, 8),
        "time": "2:00 pm",
        "venue": "Venue to be announced",
        "summary": "Kickstart of our membership drive to increase our incredible community.",
        "gallery": [
            {
                "image": "events/placeholder-stage.svg",
                "alt": "Drawing of a speaker at a lectern beside a microphone",
                "caption": "Photo placeholder",
            },
        ],
    },
    {
        "slug": "placeholder-book-fair",
        "title": "Book Fair",
        "date": date(2027, 1, 27),
        "time": "10:00 am",
        "venue": "Venue to be announced",
        "summary": "Annual book fair, with tens of activites.",
        "gallery": [],
    },
    {
        "slug": "placeholder-reading-evening",
        "title": "Placeholder Reading Evening",
        "date": date(2026, 11, 18),
        "time": "4:00 pm",
        "venue": "Sample Hall",
        "summary": "A sample past event, showing how the photographs will look.",
        "gallery": [
            {
                "image": "events/placeholder-circle.svg",
                "alt": "Drawing of readers sitting around a table with open books",
                "caption": "Photo placeholder one",
            },
            {
                "image": "events/placeholder-stage.svg",
                "alt": "Drawing of a speaker at a lectern beside a microphone",
                "caption": "Photo placeholder two",
            },
            {
                "image": "events/placeholder-books.svg",
                "alt": "Drawing of a stack of books beside a cup of tea",
                "caption": "Photo placeholder three",
            },
        ],
    },
]
