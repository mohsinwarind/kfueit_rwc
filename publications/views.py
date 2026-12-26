from django.http import Http404
from django.shortcuts import render
from django.views.decorators.http import require_safe

from .data import POSTS, SECTIONS

POSTS_BY_SLUG = {post["slug"]: post for post in POSTS}


@require_safe
def index(request):
    newest_first = sorted(POSTS, key=lambda post: post["date"], reverse=True)
    sections = [
        {**section, "posts": [p for p in newest_first if p["section"] == section["key"]]}
        for section in SECTIONS
    ]
    return render(request, "publications/index.html", {"sections": sections})


@require_safe
def post(request, slug):
    item = POSTS_BY_SLUG.get(slug)
    if item is None:
        raise Http404("No such publication")
    return render(
        request,
        "publications/reading.html",
        {"post": item, "body_template": f"publications/posts/{slug}.html"},
    )
