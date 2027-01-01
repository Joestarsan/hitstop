"""Generate a GitHub profile battle with python -m hitstop."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

from . import problems
from .covers import cover, LAYOUTS
from .profile import MOVES, THEMES, USER, fight, pull_label


def merged(player):
    query = urlencode(dict(q=f'author:{player} is:pr is:merged is:public',
                           sort='updated', order='desc', per_page=3))
    request = Request('https://api.github.com/search/issues?' + query,
                      headers={'User-Agent': 'hitstop-profile', 'Accept': 'application/vnd.github+json'})
    with urlopen(request, timeout=10) as response:
        data = json.load(response)
    if not isinstance(data, dict) or data.get('incomplete_results') or not isinstance(data.get('items'), list):
        raise ValueError('incomplete GitHub search, retry or omit --github')
    refs = []
    for item in data['items'][:3]:
        url = item.get('html_url') if isinstance(item, dict) else None
        match = re.fullmatch(r'https://github\.com/([^/]+/[^/]+)/pull/([0-9]+)', str(url))
        if not match:
            raise ValueError('unexpected GitHub pull request URL')
        refs.append('#'.join(match.groups()))
    return refs


def main(args=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('player', help='your handle')
    parser.add_argument('--style', choices=LAYOUTS, default='fight')
    parser.add_argument('--line', help='subtitle for skyline or terminal')
    parser.add_argument('--boss')
    parser.add_argument('--theme', choices=THEMES, default='ember')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--moves', nargs=3, metavar='MOVE', help='three custom move names')
    mode.add_argument('--pr', action='append', help='owner/repo#123 (repeat up to 3 times)')
    mode.add_argument('--github', action='store_true', help='look up public merged PRs on github.com')
    parser.add_argument('-o', '--output', type=Path, default=Path('fight.svg'))
    parser.add_argument('--force', action='store_true', help='replace an existing SVG')
    opts = parser.parse_args(args)
    battle = opts.style == 'fight'
    if not battle and (opts.boss or opts.github or opts.pr or opts.moves):
        parser.error('boss, PRs and moves require --style fight')
    if battle and opts.line:
        parser.error('use --style skyline or terminal with --line')
    opts.boss = opts.boss if opts.boss is not None else 'MONDAY'
    if battle and not USER.fullmatch(opts.player):
        parser.error('use your GitHub handle without @')
    if opts.output.suffix.lower() != '.svg' or opts.output.is_symlink():
        parser.error('choose a regular .svg file')
    try:
        refs = merged(opts.player) if opts.github else opts.pr or []
        if len(refs) > 3:
            raise ValueError('supply at most three PRs')
        moves = opts.moves or [pull_label(ref) for ref in refs] + list(MOVES[len(refs):])
        if battle:
            result = fight(opts.player, opts.boss, opts.theme, moves)
            alt = f'{opts.player} vs {opts.boss} / ' + ' / '.join(moves)
        else:
            line = opts.line if opts.line is not None else 'WELCOME TO MY PROFILE'
            result = cover(opts.player, line, opts.style, opts.theme)
            alt = f'{opts.player} - {line}'
        errors = problems(result)
        if errors:
            raise ValueError(', '.join(errors))
        with opts.output.open('w' if opts.force else 'x', encoding='utf8') as out:
            out.write(result)
    except FileExistsError:
        parser.error('output exists, choose -o another.svg or use --force')
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if opts.github and not refs:
        print('No public merged PRs found. Using the default moves.', file=sys.stderr)
    print(f'![{alt}]({quote(opts.output.as_posix())})')
    for ref in refs:
        print(f'[{ref}](https://github.com/{ref.replace("#", "/pull/")})')


if __name__ == '__main__':
    main()
