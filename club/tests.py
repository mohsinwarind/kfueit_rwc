"""Run with: python manage.py test   (no database is needed)"""

from datetime import date
from pathlib import Path
from smtplib import SMTPServerDisconnected
from unittest.mock import patch

from django.conf import settings
from django.core import mail
from django.template.loader import get_template
from django.test import Client, SimpleTestCase, override_settings
from django.urls import reverse

from events.data import EVENTS
from publications.data import POSTS, SECTIONS

LETTER = {
    "name": "A Reader",
    "email": "reader@example.com",
    "subject": "Hello",
    "message": "A short letter.",
}


class PageTests(SimpleTestCase):
    def test_every_page_opens(self):
        urls = [
            reverse(name)
            for name in (
                "club:home",
                "club:contact",
                "team:index",
                "publications:index",
                "events:index",
                "tabletalk:index",
            )
        ]
        urls += [reverse("publications:post", args=[p["slug"]]) for p in POSTS]
        urls += [reverse("events:detail", args=[e["slug"]]) for e in EVENTS]
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_unknown_pages_are_404(self):
        for url in ("/publications/none/", "/events/none/", "/none/"):
            self.assertEqual(self.client.get(url).status_code, 404)

    def test_urdu_post_is_right_to_left(self):
        slug = next(p["slug"] for p in POSTS if p["language"] == "ur")
        response = self.client.get(reverse("publications:post", args=[slug]))
        self.assertContains(response, 'lang="ur" dir="rtl"')

    def test_past_events_leave_the_upcoming_list(self):
        with patch("club.views.today", return_value=date(2099, 1, 1)):
            response = self.client.get("/")
        self.assertEqual(response.context["upcoming"], [])
        self.assertContains(response, "No dates are set")


class ContentTests(SimpleTestCase):
    """Catches slips made while editing the data.py files."""

    def test_slugs_are_unique_and_have_a_template(self):
        for items, folder in ((POSTS, "publications/posts"), (EVENTS, "events/details")):
            slugs = [item["slug"] for item in items]
            self.assertEqual(len(slugs), len(set(slugs)))
            for slug in slugs:
                get_template(f"{folder}/{slug}.html")

    def test_post_fields(self):
        keys = {section["key"] for section in SECTIONS}
        for post in POSTS:
            self.assertIn(post["section"], keys)
            self.assertIn(post["language"], {"ur", "en"})

    def test_colours_live_in_tokens_only(self):
        import re

        for sheet in (Path(settings.BASE_DIR) / "static/css").glob("*.css"):
            if sheet.name == "tokens.css":
                continue
            # #000 and #0000 are mask values: opaque and clear, never seen.
            found = set(re.findall(r"#[0-9a-fA-F]{3,8}\b", sheet.read_text())) - {"#000", "#0000"}
            self.assertEqual(found, set(), sheet.name)


@override_settings(
    CONTACT_CAN_SEND=True,
    CLUB_EMAIL="club@example.com",
    DEFAULT_FROM_EMAIL="site@example.com",
)
class ContactTests(SimpleTestCase):
    url = "/contact/"

    def test_letter_is_sent(self):
        response = self.client.post(self.url, LETTER, follow=True)
        self.assertContains(response, "Your letter has been sent")
        (sent,) = mail.outbox
        self.assertEqual(sent.to, ["club@example.com"])
        self.assertEqual(sent.from_email, "site@example.com")
        self.assertEqual(sent.reply_to, ["reader@example.com"])
        # The confirmation is shown once.
        self.assertNotContains(self.client.get(self.url), "has been sent")

    def test_mistakes_are_explained(self):
        response = self.client.post(self.url, {**LETTER, "email": "reader@"})
        self.assertContains(response, "look complete")
        self.assertContains(response, "A short letter.")
        self.assertEqual(mail.outbox, [])

    def test_honeypot_sends_nothing(self):
        response = self.client.post(self.url, {**LETTER, "website": "spam"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(mail.outbox, [])

    def test_mail_failure_keeps_the_letter(self):
        for error in (SMTPServerDisconnected("gone"), TimeoutError()):
            with patch("club.views.EmailMessage.send", side_effect=error), self.assertLogs("club"):
                response = self.client.post(self.url, LETTER)
            self.assertContains(response, "was not sent", status_code=503)
            self.assertContains(response, "A short letter.", status_code=503)

    @override_settings(CONTACT_CAN_SEND=False)
    def test_missing_mail_settings_are_an_error(self):
        with self.assertLogs("club"):
            response = self.client.post(self.url, LETTER)
        self.assertContains(response, "was not sent", status_code=503)

    def test_line_breaks_in_the_subject_are_removed(self):
        self.client.post(self.url, {**LETTER, "subject": "Hi\nBcc: x@example.com"})
        self.assertNotIn("\n", mail.outbox[0].subject)
        self.assertEqual(mail.outbox[0].bcc, [])

    def test_csrf_is_enforced(self):
        response = Client(enforce_csrf_checks=True).post(self.url, LETTER)
        self.assertEqual(response.status_code, 403)
