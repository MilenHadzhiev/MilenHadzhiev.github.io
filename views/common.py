from html import escape

from constants import MONTHS


def render_message(text: str) -> str:
    return f'<p class="search-message">{escape(text)}</p>'


def name_hue(name: str) -> int:
    return sum(ord(ch) * 31 ** i for i, ch in enumerate(name)) % 360


def safe_url(url: str | None) -> str:
    url = (url or '').strip()
    if not url:
        return ''
    if '://' not in url:  # 'example.com' instead of http://example.com
        url = f'https://{url}'
    return url if url.startswith(('http://', 'https://')) else ''


def display_url(url: str) -> str:
    return url.split('://', 1)[1].rstrip('/').removeprefix('www.')


def month_year(timestamp: str) -> str:
    try:
        year, month = timestamp[:4], int(timestamp[5:7])
        return f'{MONTHS[month - 1]} {int(year)}'
    except (ValueError, IndexError):
        return ''
