from django.shortcuts import render
from django.views.decorators.http import require_safe

from . import data


@require_safe
def index(request):
    return render(
        request,
        "team/index.html",
        {
            "advisor": data.FACULTY_ADVISOR,
            "co_advisors": data.CO_ADVISORS,
            "cabinet": data.CABINET,
        },
    )
