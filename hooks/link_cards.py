"""Ссылка отдельной строкой -> ссылка + карточка с названием страницы под ней.

Пишешь в тексте просто:

    https://example.com/page

и на сайте под ссылкой появляется карточка «Название страницы / example.com».
Строки внутри блоков кода (```) не трогаются.
"""
import html
import re
import urllib.request
from urllib.parse import urlparse

URL_LINE = re.compile(r"^(\s*)<?(https?://[^\s<>]+)>?\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
_cache: dict[str, str] = {}


def _title(url: str) -> str:
    if url in _cache:
        return _cache[url]
    title = ""
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                          "(KHTML, like Gecko) Chrome/130.0 Safari/537.36",
            "Accept-Language": "ru,en;q=0.8",
        })
        with urllib.request.urlopen(req, timeout=8) as r:
            raw = r.read(400_000)
            charset = r.headers.get_content_charset() or "utf-8"
        page = raw.decode(charset, "replace")
        m = (re.search(r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)', page, re.I)
             or re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:title', page, re.I)
             or re.search(r"<title[^>]*>(.*?)</title>", page, re.I | re.S))
        if m:
            title = " ".join(html.unescape(m.group(1)).split())
    except Exception:
        pass
    _cache[url] = title
    return title


def _domain(url: str) -> str:
    host = urlparse(url).netloc
    return host[4:] if host.startswith("www.") else host


def _md_escape(text: str) -> str:
    return re.sub(r"([\\\[\]*_`<>])", r"\\\1", text)


def on_page_markdown(markdown, **kwargs):
    out, in_code = [], False
    for line in markdown.split("\n"):
        if FENCE.match(line):
            in_code = not in_code
            out.append(line)
            continue
        m = None if in_code else URL_LINE.match(line)
        if not m:
            out.append(line)
            continue
        indent, url = m.groups()
        domain = _domain(url)
        title = _title(url) or domain
        out.append(f"{indent}<{url}>")
        out.append("")
        out.append(f"{indent}[**{_md_escape(title)}**<br>{_md_escape(domain)}]({url}){{ .link-card }}")
    return "\n".join(out)
