import logging
from smtplib import SMTPException

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods, require_safe

from . import calendar, data
from .dates import today
from .forms import ContactForm

logger = logging.getLogger(__name__)


@require_safe
def home(request):
    now = today()
    entries = calendar.entries()
    return render(
        request,
        "club/home.html",
        {
            "intro_urdu": data.INTRO_URDU,
            "activities": data.ACTIVITIES,
            "calendar_photo": data.CALENDAR_PHOTO,
            "calendar_placeholder": data.CALENDAR_PHOTO_PLACEHOLDER,
            "upcoming": [e for e in entries if e["date"] >= now],
            "calendar_data": {
                "today": now.isoformat(),
                "entries": [{**e, "date": e["date"].isoformat()} for e in entries],
            },
        },
    )


@require_http_methods(["GET", "HEAD", "POST"])
def contact(request):
    form = ContactForm(request.POST or None)
    failed = False
    if request.method == "POST" and form.is_valid():
        # A bot gets the same answer as a person, but nothing is sent.
        if form.is_spam or send_letter(form.cleaned_data):
            messages.success(request, "sent")
            return redirect("club:contact")
        failed = True
    return render(
        request,
        "club/contact.html",
        {"form": form, "failed": failed},
        status=503 if failed else 200,
    )


def send_letter(letter):
    """Send before responding. Returns False if the letter did not go out."""
    if not settings.CONTACT_CAN_SEND:
        logger.error("Contact form: EMAIL_HOST or CLUB_EMAIL is not set.")
        return False
    email = EmailMessage(
        subject=f"[Website] {letter['subject']}",
        body=f"From: {letter['name']} <{letter['email']}>\n\n{letter['message']}\n",
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.CLUB_EMAIL],
        reply_to=[letter["email"]],
    )
    try:
        return email.send() == 1
    except (SMTPException, OSError, ValueError):
        logger.exception("Contact form: the letter could not be sent.")
        return False
