"""
Settings for the KFUEIT Readers and Writers Club website.

There is no database: content lives in each app's data.py. Everything secret
or environment specific comes from environment variables (see .env.example).
"""

import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def env(name, default=""):
    return os.environ.get(name, "").strip() or default


# --- Core -------------------------------------------------------------------

DEBUG = env("DEBUG") == "True"
SECRET_KEY = env("SECRET_KEY") or ("local-dev-only" if DEBUG else None)
if not SECRET_KEY:
    raise ImproperlyConfigured("Set SECRET_KEY, or DEBUG=True for local work.")

EXTRA_HOSTS = [h.strip() for h in env("EXTRA_ALLOWED_HOSTS").split(",") if h.strip()]
ALLOWED_HOSTS = [".vercel.app", "localhost", "127.0.0.1", *EXTRA_HOSTS]

INSTALLED_APPS = [
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "club",
    "team",
    "publications",
    "events",
    "tabletalk",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.messages.context_processors.messages",
                "club.context_processors.site",
            ],
        },
    },
]

# No database, and so no sessions: flash messages travel in a signed cookie.
DATABASES = {}
MESSAGE_STORAGE = "django.contrib.messages.storage.cookie.CookieStorage"


# --- Security ---------------------------------------------------------------

# Vercel ends HTTPS at its proxy and reports it in this header.
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
CSRF_TRUSTED_ORIGINS = [f"https://{h}" for h in ["*.vercel.app", *EXTRA_HOSTS]]
CSRF_COOKIE_SECURE = not DEBUG
# The messages cookie follows this setting even though sessions are not used.
SESSION_COOKIE_SECURE = not DEBUG


# --- Language and time ------------------------------------------------------

LANGUAGE_CODE = "en"
TIME_ZONE = "Asia/Karachi"
USE_I18N = False
USE_TZ = True


# --- Static files -----------------------------------------------------------
# Vercel runs collectstatic during the build because STATIC_ROOT is set, and
# then serves the result from its CDN.

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"


# --- Email (contact form) ---------------------------------------------------

EMAIL_SMTP_HOST = env("EMAIL_HOST")
EMAIL_SMTP_PORT = env("EMAIL_PORT", "465")
EMAIL_SMTP_USER = env("EMAIL_HOST_USER")
CLUB_EMAIL = env("CLUB_EMAIL", EMAIL_SMTP_USER)
DEFAULT_FROM_EMAIL = env("EMAIL_FROM", EMAIL_SMTP_USER) or "website@localhost"

if EMAIL_SMTP_HOST:
    if EMAIL_SMTP_PORT not in ("465", "587"):
        raise ImproperlyConfigured("EMAIL_PORT must be 465 (SSL) or 587 (STARTTLS).")
    MAILERS = {
        "default": {
            "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
            "OPTIONS": {
                "host": EMAIL_SMTP_HOST,
                "port": int(EMAIL_SMTP_PORT),
                "username": EMAIL_SMTP_USER,
                "password": env("EMAIL_HOST_PASSWORD"),
                "use_ssl": EMAIL_SMTP_PORT == "465",
                "use_tls": EMAIL_SMTP_PORT == "587",
                "timeout": 10,
            },
        },
    }
else:
    MAILERS = {
        "default": {"BACKEND": "django.core.mail.backends.console.EmailBackend"},
    }

# In production without SMTP settings the form must report an error rather
# than pretend a letter was sent.
CONTACT_CAN_SEND = DEBUG or bool(EMAIL_SMTP_HOST and CLUB_EMAIL)
if DEBUG and not CLUB_EMAIL:
    CLUB_EMAIL = "club@localhost"


LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"club": {"handlers": ["console"], "level": "INFO"}},
}
