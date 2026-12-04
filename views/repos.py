from html import escape

import net
from constants import ACCOUNT, FEATURED, FEATURED_COUNT, ICON_FORK, ICON_STAR
from github import fetch_repos
from models.repo import Repository
from views.common import display_url, month_year, name_hue, render_message
from views.languages import language_breakdown, render_languages


def error_message(account: str, error: Exception) -> str:
    status = getattr(getattr(error, 'response', None), 'status_code', None)
    if status == 404:
        return f'No GitHub user named "{account}".'
    if status in (403, 429):
        return 'GitHub rate limit reached. Try again in a little while.'
    return f'Could not load repositories for "{account}" ({error}).'


def render_badges(repo: Repository) -> str:
    badges = ''
    if repo.fork:
        badges += f'<span class="badge" title="Forked from another repository">{ICON_FORK}Fork</span>'
    if repo.archived:
        badges += '<span class="badge" title="Read-only, no longer maintained">Archived</span>'
    return badges


def render_repo_head(repo: Repository) -> str:
    title = escape(repo.name)
    if repo.html_url:
        title = f'<a class="repo-title" href="{escape(repo.html_url)}" rel="noopener">{title}</a>'
    return (
        '<header class="repo-head">'
        f'<span class="repo-avatar" aria-hidden="true">{escape(repo.name[:1].upper())}</span>'
        f'<h3>{title}{render_badges(repo)}</h3>'
        '</header>'
    )


def render_repo_body(repo: Repository, languages: dict[str, float]) -> str:
    parts = []
    if repo.description:
        parts.append(f'<p class="repo-desc">{escape(repo.description)}</p>')
    if repo.topics:
        topics = ''.join(f'<li>{escape(topic)}</li>' for topic in repo.topics[:6])
        parts.append(f'<ul class="topics">{topics}</ul>')
    if languages:
        parts.append(render_languages(languages))
    elif repo.language:
        parts.append(render_languages({repo.language: 100}))
    return ''.join(parts)


def render_repo_meta(repo: Repository) -> str:
    meta = []
    if repo.stars:
        meta.append(f'<span title="Stars">{ICON_STAR}{repo.stars}</span>')
    if repo.forks_count:
        meta.append(f'<span title="Forks">{ICON_FORK}{repo.forks_count}</span>')
    updated = month_year(repo.pushed_at)
    if updated:
        meta.append(f'<span>Updated {updated}</span>')
    return f'<div class="repo-meta">{"".join(meta)}</div>' if meta else ''


def render_homepage_link(repo: Repository) -> str:
    homepage = repo.homepage or ''
    if not homepage.startswith(('http://', 'https://')):
        return ''
    return (
        f'<a class="repo-link" href="{escape(homepage)}" rel="noopener">'
        f'<span>{escape(display_url(homepage))}</span><span aria-hidden="true">↗</span></a>'
    )


def render_repo_foot(repo: Repository) -> str:
    footer = render_repo_meta(repo) + render_homepage_link(repo)
    return f'<footer class="repo-foot">{footer}</footer>' if footer else ''


def render_repo(repo: Repository, languages: dict[str, float], featured: bool = False) -> str:
    content = render_repo_head(repo) + render_repo_body(repo, languages) + render_repo_foot(repo)
    css = 'repo repo--featured' if featured else 'repo'
    return f'<li class="{css}" style="--hue:{name_hue(repo.name)}">{content}</li>'


def pick_featured(account: str, repos: list[Repository]) -> list[Repository]:
    if account.lower() == ACCOUNT.lower() and FEATURED:
        by_name = {repo.name.lower(): repo for repo in repos}
        return [by_name[name.lower()] for name in FEATURED if name.lower() in by_name]
    own = [repo for repo in repos if not repo.fork and not repo.archived]
    own.sort(key=lambda repo: (repo.stars, repo.pushed_at), reverse=True)
    return own[:FEATURED_COUNT]


def render_section(title: str, items: list[str], cls: str) -> str:
    return (
        f'<section class="projects"><h2 class="section-title">{escape(title)}</h2>'
        f'<ul class="repos {cls}">{"".join(items)}</ul></section>'
    )


def render_repos(account: str) -> str:
    try:
        repos = fetch_repos(account)
    except net.HTTPError as error:
        return render_message(error_message(account, error))
    if not repos:
        return render_message(f'{account} has no public repositories.')

    repos.sort(key=lambda repo: repo.name.lower())
    featured = pick_featured(account, repos)
    rest = [repo for repo in repos if repo not in featured]

    html = ''
    if featured:
        cards = [render_repo(repo, language_breakdown(repo), featured=True) for repo in featured]
        html += render_section('Featured', cards, 'repos--featured')
    if rest:
        cards = [render_repo(repo, language_breakdown(repo)) for repo in rest]
        html += render_section('More projects' if featured else 'Projects', cards, '')
    return html
