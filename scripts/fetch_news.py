"""Placeholder news search helper.

This file is intended as a starting point for a real web/news collection layer.
Add your preferred search engine, crawler, or RSS source here.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class NewsRequest:
    query: str


def build_query(request: NewsRequest) -> str:
    return request.query.strip()


if __name__ == "__main__":
    req = NewsRequest(query="2330.TW latest news")
    print(build_query(req))
