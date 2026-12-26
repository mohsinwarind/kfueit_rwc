from django.shortcuts import render
from django.views.decorators.http import require_safe

from .data import BOOKS


@require_safe
def index(request):
    return render(request, "tabletalk/index.html", {"books": BOOKS})
