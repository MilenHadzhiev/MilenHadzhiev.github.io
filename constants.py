import os
import re

TOKEN = os.environ.get('GITHUB_TOKEN')

ACCOUNT = 'MilenHadzhiev'

FEATURED: list[str] = []
FEATURED_COUNT = 3

CONTACT_EMAIL = 'milenhadzhiev@proton.me'

HEADERS = {
    'Accept': 'application/vnd.github+json',
    'User-Agent': 'MilenHadzhiev',
}
if TOKEN:
    HEADERS['Authorization'] = f'Bearer {TOKEN}'


TOP_LANGUAGES = 3
USERNAME_PATTERN = r'[A-Za-z0-9](?:[A-Za-z0-9]|-(?=[A-Za-z0-9])){0,38}'
USERNAME = re.compile(USERNAME_PATTERN)


LANGUAGE_COLORS = {
    'Python': '#3572a5', 'JavaScript': '#f1e05a', 'TypeScript': '#3178c6',
    'HTML': '#e34c26', 'CSS': '#663399', 'Shell': '#89e051', 'C': '#555555',
    'C++': '#f34b7d', 'C#': '#178600', 'Java': '#b07219', 'Go': '#00add8',
    'Rust': '#dea584', 'Kotlin': '#a97bff', 'Swift': '#f05138', 'Ruby': '#701516',
    'PHP': '#4f5d95', 'Dockerfile': '#384d54', 'Makefile': '#427819',
    'Jupyter Notebook': '#da5b0b', 'Lua': '#000080', 'Dart': '#00b4ab',
}


def icon(paths: str, view: int = 16) -> str:
    return f'<svg class="icon" viewBox="0 0 {view} {view}" aria-hidden="true">{paths}</svg>'


MONTHS = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')


ICON_FORK = icon(
    '<circle cx="4" cy="3" r="1.6"/><circle cx="12" cy="3" r="1.6"/><circle cx="8" cy="13" r="1.6"/>'
    '<path d="M4 4.6v1.4a2 2 0 0 0 2 2h4a2 2 0 0 0 2-2V4.6M8 8v3.4"/>'
)
ICON_STAR = icon('<path d="m8 1.8 1.9 3.9 4.3.6-3.1 3 .7 4.3L8 11.6l-3.8 2 .7-4.3-3.1-3 4.3-.6z"/>')
ICON_PIN = icon('<path d="M8 14.5s-4.5-4.2-4.5-7.8a4.5 4.5 0 0 1 9 0c0 3.6-4.5 7.8-4.5 7.8z"/><circle cx="8" cy="6.6" r="1.6"/>')
ICON_BRIEFCASE = icon('<rect x="1.8" y="4.5" width="12.4" height="9" rx="1.5"/><path d="M5.5 4.5V3a1 1 0 0 1 1-1h3a1 1 0 0 1 1 1v1.5M1.8 8.5h12.4"/>')
ICON_MAIL = icon('<rect x="1.5" y="3" width="13" height="10" rx="1.5"/><path d="m2 4 6 5 6-5"/>')
ICON_LINK = icon('<path d="M6.5 9.5a3 3 0 0 0 4.2 0l2.3-2.3a3 3 0 0 0-4.2-4.2l-.8.8M9.5 6.5a3 3 0 0 0-4.2 0L3 8.8A3 3 0 0 0 7.2 13l.8-.8"/>')
ICON_GITHUB = icon(
    '<path class="fill" d="M8 .2a8 8 0 0 0-2.5 15.6c.4 0 .5-.2.5-.4v-1.5c-2.2.5-2.7-1-2.7-1-.4-.9-.9-1.2'
    '-.9-1.2-.7-.5.1-.5.1-.5.8.1 1.2.8 1.2.8.7 1.3 1.9.9 2.3.7.1-.5.3-.9.5-1.1-1.8-.2-3.6-.9-3.6-4 0-.9.3'
    '-1.6.8-2.1-.1-.2-.4-1 .1-2.1 0 0 .7-.2 2.2.8a7.6 7.6 0 0 1 4 0c1.5-1 2.2-.8 2.2-.8.4 1.1.2 1.9.1 2.1'
    '.5.6.8 1.3.8 2.1 0 3.1-1.9 3.8-3.7 4 .3.3.6.8.6 1.5v2.2c0 .2.1.5.6.4A8 8 0 0 0 8 .2z"/>'
)

