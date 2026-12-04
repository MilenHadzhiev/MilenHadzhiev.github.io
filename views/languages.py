from html import escape

import net
from constants import LANGUAGE_COLORS, TOP_LANGUAGES
from models.repo import Repository
from views.common import name_hue


def language_breakdown(repo: Repository) -> dict[str, float]:
    """Top languages by share; {} when unavailable (e.g. rate limited)."""
    try:
        languages = repo.languages
    except (net.NeedFetch, net.HTTPError):
        return {}
    top = sorted(languages.items(), key=lambda item: item[1], reverse=True)
    return dict(top[:TOP_LANGUAGES])


def language_color(name: str) -> str:
    if name in LANGUAGE_COLORS:
        return LANGUAGE_COLORS[name]
    return f'hsl({name_hue(name)} 55% 55%)'


def render_languages(languages: dict[str, float]) -> str:
    bar = ''.join(
        f'<span style="--c:{language_color(name)};--w:{pct:g}%" title="{escape(name)} {pct:g}%"></span>'
        for name, pct in languages.items()
    )
    legend = ''.join(
        f'<li style="--c:{language_color(name)}">{escape(name)} <span>{pct:g}%</span></li>'
        for name, pct in languages.items()
    )
    return f'<div class="lang-bar" aria-hidden="true">{bar}</div><ul class="lang-legend">{legend}</ul>'
