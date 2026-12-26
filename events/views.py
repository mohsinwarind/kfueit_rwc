from django.http import Http404
from django.shortcuts import render
from django.views.decorators.http import require_safe

from club.dates import today

from .data import EVENTS

EVENTS_BY_SLUG = {event["slug"]: event for event in EVENTS}


@require_safe
def index(request):
    now = today()
    by_date = sorted(EVENTS, key=lambda event: event["date"])
    return render(
        request,
        "events/index.html",
        {
            "upcoming": [e for e in by_date if e["date"] >= now],
            "past": [e for e in reversed(by_date) if e["date"] < now],
        },
    )


@require_safe
def detail(request, slug):
    event = EVENTS_BY_SLUG.get(slug)
    if event is None:
        raise Http404("No such event")
    return render(
        request,
        "events/detail.html",
        {
            "event": event,
            "is_past": event["date"] < today(),
            "body_template": f"events/details/{slug}.html",
        },
    )
