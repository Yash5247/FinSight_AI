"""Small in-process rate limit. A multi-instance deploy needs a shared store."""

import time

from app.core.exceptions import RateLimitError

_windows: dict[str, list[float]] = {}


def enforce_rate_limit(owner_id: str, limit: int) -> None:
    now = time.monotonic()
    window = _windows.setdefault(owner_id, [])
    window[:] = [stamp for stamp in window if now - stamp < 60]
    if len(window) >= limit:
        raise RateLimitError("Rate limit exceeded. Try again in a minute.")
    window.append(now)


def reset_rate_limits() -> None:
    _windows.clear()
