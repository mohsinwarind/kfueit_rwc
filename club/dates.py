"""Pakistan time, whatever the server's own clock says."""

from django.utils import timezone


def today():
    """Today's date in Asia/Karachi (TIME_ZONE in settings)."""
    return timezone.localdate()
