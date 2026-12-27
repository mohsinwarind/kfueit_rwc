"""
Books discussed at TableTalks, in shelf order.

To add a book: one entry here, plus its cover in static/images/books/ (portrait,
about 2:3). If the cover file is missing, a typographic cover is drawn instead.

  language     "ur" or "en": font and direction of the title
  placeholder  True shows a "Sample" label; leave it out for real books
"""

from datetime import date

NOTE = "Sample entry. Replace this with a line or two about what the table made of the book."

# Random books for now: these are not a record of real sessions.
BOOKS = [
    {
        "title": "The Stranger",
        "author": "Albert Camus",
        "date": date(2026, 12, 9),
        "note": NOTE,
        "cover": "books/the-stranger.jpg",
        "language": "en",
        "placeholder": True,
    },
    {
        "title": "آگ کا دریا",
        "author": "قرۃ العین حیدر",
        "date": date(2026, 11, 25),
        "note": NOTE,
        "cover": "books/aag-ka-darya.jpg",
        "language": "ur",
        "placeholder": True,
    },
    {
        "title": "Animal Farm",
        "author": "George Orwell",
        "date": date(2026, 11, 11),
        "note": NOTE,
        "cover": "books/animal-farm.jpg",
        "language": "en",
        "placeholder": True,
    },
    {
        "title": "To the Lighthouse",
        "author": "Virginia Woolf",
        "date": date(2026, 10, 28),
        "note": NOTE,
        "cover": "books/to-the-lighthouse.jpg",
        "language": "en",
        "placeholder": True,
    },
    {
        "title": "زاویہ",
        "author": "اشفاق احمد",
        "date": date(2026, 10, 14),
        "note": NOTE,
        "cover": "books/zavia.jpg",
        "language": "ur",
        "placeholder": True,
    },
    {
        "title": "The Metamorphosis",
        "author": "Franz Kafka",
        "date": date(2026, 9, 30),
        "note": NOTE,
        "cover": "books/the-metamorphosis.jpg",
        "language": "en",
        "placeholder": True,
    },
    {
        "title": "Notes from Underground",
        "author": "Fyodor Dostoevsky",
        "date": date(2026, 9, 16),
        "note": NOTE,
        "cover": "books/notes-from-underground.jpg",
        "language": "en",
        "placeholder": True,
    },
    {
        "title": "بانگِ درا",
        "author": "علامہ محمد اقبال",
        "date": date(2026, 9, 2),
        "note": NOTE,
        "cover": "books/bang-e-dara.jpg",
        "language": "ur",
        "placeholder": True,
    },
    {
        "title": "Sapiens",
        "author": "Yuval Noah Harari",
        "date": date(2026, 5, 20),
        "note": "A Brief History of HumanKind",
        "cover": "books/Sapiens.webp",
        "language": "en",
        # "placeholder": True,
    },
]
