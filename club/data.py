"""
Everything editable on the shared parts of the site and the home page.
Image names are relative to static/images/.
"""

from datetime import date

# --- Site-wide --------------------------------------------------------------

SITE = {
    "name": "KFUEIT Readers and Writers Club",
    "university": "Khwaja Fareed University of Engineering & Information Technology",
    "club_logo": "logos/club.png",
    "university_logo": "logos/university.png",
    # Placeholder links: put the club's real pages here.
    "instagram": "https://www.instagram.com/your-club-page",
    "facebook": "https://www.facebook.com/your-club-page",
}

# (label, url name)
NAV = [
    ("Home", "club:home"),
    ("Team", "team:index"),
    ("Publications", "publications:index"),
    ("Events", "events:index"),
    ("TableTalks", "tabletalk:index"),
    ("Contact", "club:contact"),
]

# --- Home: opening text -----------------------------------------------------

INTRO_URDU = [
    "ادب ،امن، محبت ،امید، روشنی، شعور۔",
    "غرض فلسفہ زندگی کے تمام لازم پہلوؤں کا احاطہ کرنے کی ایک جہد۔",
]

# --- Home: activities -------------------------------------------------------

ACTIVITIES = [
    {
        "title": "TableTalks",
        "text": "One book, one table, and everyone who has something to say about it.",
        "url_name": "tabletalk:index",
        "image": "home/activity-tabletalks.svg",
    },
    {
        "title": "Publications",
        "text": "Poems, short stories and blogs by our members, in Urdu and English.",
        "url_name": "publications:index",
        "image": "home/activity-publications.svg",
    },
    {
        "title": "Events",
        "text": "Readings, talks and evenings on campus, with photographs from each.",
        "url_name": "events:index",
        "image": "home/activity-events.svg",
    },
]

# --- Home: calendar ---------------------------------------------------------

# Photo behind the calendar. Until home/tabletalk.jpg exists, the drawing is used.
CALENDAR_PHOTO = "home/tabletalk.png"
# CALENDAR_PHOTO_PLACEHOLDER = "home/tabletalk-placeholder.svg"

# Everything in events/data.py appears on the calendar by itself. List here only
# the dates that have no event page, such as TableTalk sessions and deadlines.
# All of these are placeholders.
CALENDAR = [
    {
        "date": date(2026, 12, 30),
        "time": "4:00 pm",
        "kind": "TableTalk",
        "title": "Placeholder TableTalk: year-end session",
        "venue": "Venue to be announced",
        "text": "Sample entry. Replace it in club/data.py.",
    },
    {
        "date": date(2027, 1, 13),
        "time": "3:00 pm",
        "kind": "TableTalk",
        "title": "Placeholder TableTalk: first book of the year",
        "venue": "Venue to be announced",
        "text": "Sample entry. Replace it in club/data.py.",
    },
    {
        "date": date(2027, 1, 20),
        "time": "",
        "kind": "Publication",
        "title": "Placeholder deadline for submissions",
        "venue": "",
        "text": "Sample entry. Replace it in club/data.py.",
    },
    {
        "date": date(2027, 2, 10),
        "time": "3:00 pm",
        "kind": "TableTalk",
        "title": "Placeholder TableTalk: February book",
        "venue": "Venue to be announced",
        "text": "Sample entry. Replace it in club/data.py.",
    },
]

# --- Footer: writers, left to right -----------------------------------------


def _writer(name, slug):
    # Add writers/<slug>.png (transparent, cut off at the chest, no empty space
    # below the shoulders) and it replaces the drawn silhouette.
    return {
        "name": name,
        "image": f"writers/{slug}.png",
        "placeholder": f"writers/{slug}.svg",
    }


WRITERS = [
    _writer("Faiz Ahmed Faiz", "faiz-ahmed-faiz"),
    _writer("Albert Camus", "albert-camus"),
    _writer("Allama Iqbal", "allama-iqbal"),
    _writer("Franz Kafka", "franz-kafka"),
    _writer("Saadat Hasan Manto", "saadat-hasan-manto"),
    _writer("Fyodor Dostoevsky", "fyodor-dostoevsky"),
    _writer("Parveen Shakir", "parveen-shakir"),
    _writer("Yuval Noah Harari", "yuval-noah-harari"),
    _writer("Rumi", "rumi"),
    _writer("Virginia Woolf", "virginia-woolf"),
    _writer("Mirza Ghalib", "mirza-ghalib"),
    _writer("Leo Tolstoy", "leo-tolstoy"),
    # Harari and Rumi are listed a second time in the brief. Delete these two
    # lines to show each writer once.
    # _writer("Yuval Noah Harari", "yuval-noah-harari"),
    # _writer("Rumi", "rumi"),
    _writer("George Orwell", "george-orwell"),
    _writer("Ahmad Faraz", "ahmad-faraz"),
    _writer("Qurratulain Hyder", "qurratulain-hyder"),
    _writer("Ashfaq Ahmed", "ashfaq-ahmed"),
]
