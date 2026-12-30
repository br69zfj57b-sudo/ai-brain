"""Europe/Berlin timestamp helpers."""

from __future__ import annotations

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

BERLIN_TZ = ZoneInfo("Europe/Berlin")


def now_berlin() -> str:
    """Return current time formatted in Europe/Berlin with zone abbreviation."""
    return datetime.now(BERLIN_TZ).strftime("%Y-%m-%d %H:%M %Z")


def ms_to_berlin(ms: int | float | None) -> str:
    """Convert epoch milliseconds to Europe/Berlin string."""
    if ms is None:
        return now_berlin()
    dt = datetime.fromtimestamp(float(ms) / 1000.0, tz=timezone.utc).astimezone(BERLIN_TZ)
    return dt.strftime("%Y-%m-%d %H:%M %Z")


def mtime_to_berlin(ts: float) -> str:
    """Convert POSIX seconds timestamp to Europe/Berlin string."""
    dt = datetime.fromtimestamp(ts, tz=timezone.utc).astimezone(BERLIN_TZ)
    return dt.strftime("%Y-%m-%d %H:%M %Z")
