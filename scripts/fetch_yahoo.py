"""Placeholder Yahoo Finance fetch helper.

This file is intended as a starting point for a real Yahoo Finance client.
Add browser automation, scraping, or API integration as needed.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class YahooRequest:
    ticker: str


def quote_url(request: YahooRequest) -> str:
    return f"https://finance.yahoo.com/quote/{request.ticker}/"


def analysis_url(request: YahooRequest) -> str:
    return f"https://finance.yahoo.com/quote/{request.ticker}/analysis/"


def news_url(request: YahooRequest) -> str:
    return f"https://finance.yahoo.com/quote/{request.ticker}/news/"


if __name__ == "__main__":
    req = YahooRequest(ticker="2330.TW")
    print(quote_url(req))
    print(analysis_url(req))
    print(news_url(req))
