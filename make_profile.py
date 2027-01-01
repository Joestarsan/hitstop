"""Write a new profile draft from reviewed public information, entirely offline."""
import argparse
import html
import json
import re
from pathlib import Path

from hitstop import problems
from hitstop.covers import cover
from hitstop.profile import MOVES, THEMES, USER, fight


def clean(value, limit=250):
    if not isinstance(value, str) or not 0 < len(value.strip()) <= limit or any(ord(ch) < 32 for ch in value):
        raise ValueError('expected a single nonempty line of text')
    return value.strip()


def md(value):
    return re.sub(r'([\\*_\x60\[\]~#!|])', r'\\\1', html.escape(value, quote=False))


def draft(data):
    handle = clean(data['login'])
    if not USER.fullmatch(handle):
        raise ValueError('invalid login')
    style = data.get('style', 'terminal')
    theme = data.get('theme', 'violet')
    if theme not in THEMES or style not in ('terminal', 'skyline', 'fight'):
        raise ValueError('unknown style or theme')
    if style == 'fight':
        art = fight(handle, data.get('boss', 'MONDAY'), theme, data.get('moves', MOVES))
    else:
        art = cover(handle, data['line'], style, theme)
    if problems(art):
        raise ValueError('invalid SVG')
    alt = html.unescape(art.split('<title>')[1].split('</title>')[0])
    intro = clean(data['intro'], 400)
    sections = [f'![{md(alt)}](profile.svg)', md(intro)]
    rendered = [f'<img alt="{html.escape(alt)}" src="profile.svg"><p>{html.escape(intro)}</p>']
    rows = []
    for project in data.get('projects', []):
        # Accept explicit public first-party metadata only. Never infer missing visibility.
        if (project.get('private') is not False or project.get('fork') is not False
                or project.get('visibility', 'public') != 'public' or project.get('archived') is not False):
            continue
        full = project['full_name']
        if not re.fullmatch(re.escape(handle) + r'/[a-zA-Z0-9_.-]{1,100}', full, re.I):
            continue
        name = full.split('/')[1]
        if name.lower() in ('.', '..', handle.lower()) or any(n.lower() == name.lower() for n, _, _ in rows):
            continue
        rows.append((name, 'https://github.com/' + full, clean(project['summary'])))
        if len(rows) == 3:
            break
    if rows:
        heading = clean(data.get('heading', 'Selected work'), 70)
        sections += ['## ' + md(heading), '\n'.join(f'- [{md(n)}]({url}) — {md(s)}' for n, url, s in rows)]
        rendered.append(f'<h2>{html.escape(heading)}</h2><ul>' + ''.join(
            f'<li><a href="{url}">{html.escape(n)}</a> — {html.escape(s)}</li>' for n, url, s in rows) + '</ul>')
    body = ''.join(rendered)
    preview = ('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
               '<title>Local profile preview</title><style>body{margin:auto;background:#80848b;padding:2vw;'
               'font:16px/1.6 system-ui}article{margin:1rem auto;max-width:890px;padding:4%;background:white;'
               'color:#17212b;border-radius:10px;overflow-wrap:anywhere}img{width:100%}a{color:#0969da}'
               '.dark{background:#0d1117;color:#f0f6fc}.dark a{color:#58a6ff}.small{max-width:350px}'
               '</style>' + ''.join(f'<article class="{cls}">{body}</article>' for cls in ('', 'dark', 'small')))
    return {'profile.svg': art, 'README.md': '\n\n'.join(sections) + '\n', 'preview.html': preview}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('destination', type=Path, help='new directory for the preview')
    args = parser.parse_args()
    try:
        files = draft(json.loads(args.input.read_text('utf8')))
        args.destination.mkdir()
        for name, content in files.items():
            (args.destination / name).write_text(content, encoding='utf8')
    except (OSError, KeyError, TypeError, ValueError, AttributeError) as exc:
        parser.error(str(exc))
    print(args.destination / 'preview.html')
