"""Caller identity. A document id is not an authorization check."""

from typing import Optional

from fastapi import Header, HTTPException

_TOKEN = __import__("re").compile(r"^[A-Za-z0-9_-]{8,128}$")


def require_owner(x_owner_token: Optional[str] = Header(default=None, alias="X-Owner-Token")) -> str:
    if not x_owner_token or not _TOKEN.fullmatch(x_owner_token):
        raise HTTPException(status_code=401, detail="X-Owner-Token header is required")
    return x_owner_token
