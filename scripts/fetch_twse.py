"""Placeholder TWSE fetch helper.

This file is intended as a starting point for a real TWSE client.
Add HTTP fetching, parsing, normalization, and caching as needed.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TwseRequest:
    ticker: str
    date: str | None = None


def build_url(request: TwseRequest) -> str:
    """Return a placeholder TWSE URL pattern."""
    base = "https://openapi.twse.com.tw/v1"
    return f"{base}/exchangeReport/MI_INDEX?date={request.date or ''}&response=json"


if __name__ == "__main__":
    req = TwseRequest(ticker="2330.TW")
    print(build_url(req))
