"""WASI entry point. Prints one JSON line:

  {"need": [urls...]}   fetch these, add them to /data/responses.json, run again
  {"html": "..."}       finished markup for #output
"""
import json
import os

import net
from constants import ACCOUNT, USERNAME
from github import load_profile
from views.common import render_message
from views.profile import render_profile
from views.repos import render_repos
from views.toolbar import render_toolbar


def main() -> None:
    account = os.environ.get('GITHUB_USER', '').strip() or ACCOUNT
    if not USERNAME.fullmatch(account):
        html = render_toolbar(account) + render_message(f'"{account}" is not a valid GitHub username.')
        print(json.dumps({'html': html}))
        return

    profile, socials = load_profile(account)
    try:
        body = render_repos(account)
    except net.NeedFetch:
        body = ''

    if net.MISSING:
        print(json.dumps({'need': net.MISSING}))
    else:
        print(json.dumps({'html': render_toolbar(account) + render_profile(account, profile, socials) + body}))


if __name__ == '__main__':
    main()
