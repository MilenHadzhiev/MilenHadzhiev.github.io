from html import escape

from constants import ACCOUNT, CONTACT_EMAIL, ICON_BRIEFCASE, ICON_GITHUB, ICON_LINK, ICON_MAIL, ICON_PIN
from views.common import display_url, safe_url


def render_contact(email: str) -> str:
    return (
        f'<button type="button" class="profile-link profile-link--primary" data-copy="{escape(email)}" '
        f'title="Copy {escape(email)}">{ICON_MAIL}Get in touch</button>'
    )


def render_avatar(profile: dict, name: str) -> str:
    avatar = safe_url(profile.get('avatar_url'))
    if avatar:
        sep = '&' if '?' in avatar else '?'
        return f'<img class="profile-avatar" src="{escape(avatar)}{sep}s=192" alt="" width="96" height="96">'
    return f'<span class="profile-avatar profile-avatar--initial" aria-hidden="true">{escape(name[:1].upper())}</span>'


def render_facts(profile: dict) -> str:
    facts = []
    if profile.get('location'):
        facts.append(f'<li>{ICON_PIN}{escape(profile["location"])}</li>')
    if profile.get('company'):
        facts.append(f'<li>{ICON_BRIEFCASE}{escape(profile["company"])}</li>')
    return f'<ul class="profile-facts">{"".join(facts)}</ul>' if facts else ''


def social_label(provider: str, url: str) -> str:
    if provider == 'linkedin':
        return 'LinkedIn'
    if provider and provider != 'generic':
        return provider.capitalize()
    return display_url(url)


def render_extra_links(profile: dict, socials: list[dict], github_url: str) -> list[str]:
    blog = safe_url(profile.get('blog'))
    extra = [('', blog)] if blog else []
    extra += [(item.get('provider', ''), safe_url(item.get('url'))) for item in socials]

    links = []
    seen = {github_url.rstrip('/').lower()}
    for provider, url in extra:
        key = url.rstrip('/').lower()
        if not url or key in seen:
            continue
        seen.add(key)
        label = social_label(provider, url)
        links.append(f'<a class="profile-link" href="{escape(url)}" rel="noopener me">{ICON_LINK}{escape(label)}</a>')
    return links


def render_links(login: str, profile: dict, socials: list[dict]) -> str:
    github_url = safe_url(profile.get('html_url')) or f'https://github.com/{login}'

    links = []
    email = profile.get('email') or CONTACT_EMAIL
    if login.lower() == ACCOUNT.lower() and email:
        links.append(render_contact(email))
    links.append(f'<a class="profile-link" href="{escape(github_url)}" rel="noopener">{ICON_GITHUB}GitHub</a>')
    links += render_extra_links(profile, socials, github_url)
    return f'<nav class="profile-links" aria-label="Contact and profiles">{"".join(links)}</nav>'


def render_profile(account: str, profile: dict, socials: list[dict]) -> str:
    login = profile.get('login') or account
    name = profile.get('name') or login

    bio = f'<p class="profile-bio">{escape(profile["bio"])}</p>' if profile.get('bio') else ''
    handle = f'<p class="profile-handle">@{escape(login)}</p>' if name != login else ''
    return (
        '<header class="profile">'
        f'{render_avatar(profile, name)}'
        '<div class="profile-text">'
        f'<h1>{escape(name)}</h1>{handle}{bio}{render_facts(profile)}'
        f'{render_links(login, profile, socials)}'
        '</div>'
        '</header>'
    )
