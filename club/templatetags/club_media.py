"""
Image lookup for templates.

Images are named in data.py, relative to static/images/. When the named file
does not exist yet the placeholder is used, so adding a picture only ever means
dropping a file in the right folder.
"""

from functools import lru_cache

from django import template
from django.conf import settings
from django.contrib.staticfiles import finders
from django.templatetags.static import static

register = template.Library()


@lru_cache(maxsize=None)
def _exists_cached(path):
    return finders.find(path) is not None


def image_exists(name):
    if not name:
        return False
    path = f"images/{name}"
    return finders.find(path) is not None if settings.DEBUG else _exists_cached(path)


@register.simple_tag
def picture(name, fallback=""):
    """URL of static/images/<name>, else of the fallback, else ""."""
    if image_exists(name):
        return static(f"images/{name}")
    return static(f"images/{fallback}") if fallback else ""
