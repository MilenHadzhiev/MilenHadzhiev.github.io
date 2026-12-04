from html import escape

from constants import ACCOUNT, USERNAME_PATTERN


def render_search(account: str) -> str:
    return (
        '<form class="search" method="get" role="search">'
        f'<input id="user" name="user" type="search" value="{escape(account)}" '
        'placeholder="GitHub username" autocomplete="off" spellcheck="false" '
        f'maxlength="39" pattern="{escape(USERNAME_PATTERN)}" required>'
        '<label class="search-toggle" for="user" title="Search GitHub user">'
        '<span class="visually-hidden">GitHub username</span>'
        '<svg viewBox="0 0 24 24" aria-hidden="true">'
        '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
        '</label>'
        '</form>'
    )


def render_toolbar(account: str) -> str:
    note = ''
    if account.lower() != ACCOUNT.lower():
        note = (
            '<p class="viewing">Showing '
            f'<strong>{escape(account)}</strong>'
            f'<a href="./">Back to {escape(ACCOUNT)}</a></p>'
        )
    return f'<div class="toolbar">{note}{render_search(account)}</div>'
