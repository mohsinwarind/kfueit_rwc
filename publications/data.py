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
        "title": "نمونے کی نظم",
        "author": "فرضی شاعر",
        "date": date(2026, 12, 12),
        "language": "ur",
        "excerpt": "یہ مصرع صرف جگہ بھرنے کو لکھا گیا ہے\nاصل نظم آئے گی تو یہ چپ ہو جائے گا",
    },
    {
        "slug": "placeholder-poem",
        "section": "poetry",
        "title": "Placeholder Poem",
        "author": "Sample Poet",
        "date": date(2026, 12, 5),
        "language": "en",
        "excerpt": "This line is here to hold the page,\nthe next one holds it too.",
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
        "title": "Placeholder Story",
        "author": "Sample Author",
        "date": date(2026, 11, 20),
        "language": "en",
        "excerpt": "Once upon a time there was a sample paragraph. It had no plot and knew it would be replaced.",
    },
    {
        "slug": "namoona-blog",
        "section": "blogs",
        "title": "نمونے کا بلاگ",
        "author": "فرضی لکھاری",
        "date": date(2026, 11, 14),
        "language": "ur",
        "excerpt": "یہ بلاگ صرف یہ دکھانے کے لیے ہے کہ اردو تحریر اس صفحے پر کیسی نظر آئے گی۔",
    },
    {
        "slug": "placeholder-blog",
        "section": "blogs",
        "title": "Placeholder Blog Post",
        "author": "Sample Blogger",
        "date": date(2026, 11, 7),
        "language": "en",
        "excerpt": "A pretend post about nothing in particular, here to show how a real one will sit on the page.",
    },
]
