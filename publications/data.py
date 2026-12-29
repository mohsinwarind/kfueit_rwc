"""
Published work.

To publish something:
  1. Add an entry to POSTS. The newest date is shown first in its section.
  2. Write the text in templates/publications/posts/<slug>.html.

language is "ur" or "en" and sets the font and direction of the card and page.
"""

from datetime import date

SECTIONS = [
    {"key": "poetry", "title": "Poetry"},
    {"key": "stories", "title": "Short Stories"},
    {"key": "blogs", "title": "Blogs"},
]

# All six are placeholders. Delete them once real work is added.
POSTS = [
    {
        "slug": "namoona-nazm",
        "section": "poetry",
        "title": "چند روز اور مری جان، فقط چند ہی روز",
        "author": " فیض احمد فیض",
        "date": date(2026, 12, 12),
        "language": "ur",
        # "excerpt": "یہ مصرع صرف جگہ بھرنے کو لکھا گیا ہے\nاصل نظم آئے گی تو یہ چپ ہو جائے گا",
    },
    {
        "slug": "placeholder-poem",
        "section": "poetry",
        "title": "O Me! O Life!",
        "author": "Walt Whitman",
        "date": date(2026, 12, 5),
        "language": "en",
        "excerpt": "Of the endless trains of the faithless, of cities fill'd with the foolish;",
    },
    {
        "slug": "namoona-kahani",
        "section": "stories",
        "title": "نمونے کی کہانی",
        "author": "فرضی کہانی کار",
        "date": date(2026, 11, 28),
        "language": "ur",
        "excerpt": "یہ ایک فرضی کہانی ہے جس کا کوئی کردار نہیں۔ جو کردار آنے والا تھا وہ ابھی راستے میں ہے۔",
    },
    {
        "slug": "placeholder-story",
        "section": "stories",
        "title": "A Frankenstine Monster",
        "author": "Asad Muhammad",
        "date": date(2026, 11, 20),
        "language": "en",
        "excerpt": "Once upon a time there was a sample paragraph. It had no plot and knew it would be replaced.",
    },
    {
        "slug": "namoona-blog",
        "section": "blogs",
        "title": " منٹو اور معاشرے کا آئینہ ",
        "author": "منٹو",
        "date": date(2026, 11, 14),
        "language": "ur",
        "excerpt":"اگر آپ میری کہانیوں کو برداشت نہیں کر سکتے تو اس کا مطلب یہ ہے کہ زمانہ ناقابلِ برداشت ہے",
    },
    {
        "slug": "placeholder-blog",
        "section": "blogs",
        "title": "Are we all pretending to be saint?",
        "author": "John Rutherford",
        "date": date(2026, 11, 7),
        "language": "en",
        "excerpt": "A pretend post about nothing in particular, here to show how a real one will sit on the page.",
    },
    {
            "slug": "we_are_not_we",
            "section": "blogs",
            "title": "We are not we",
            "author": "M. Mohsin",
            "date": date(2025, 11, 23),
            "language": "en",
            "excerpt": "In the contemporary epoch, the best escape from the absurdity of our existence is to be found in individuality, which is derived from free will. But do we humans actually possess free will? Or do we even have the conscious self to truly contemplate the mere meaning of our existence?",
        },
]
