"""A self-contained profile battle, drawn without system fonts or artwork files."""
import re

from . import Actor, Loop, burst, ease_out, ring, svg, thrust
from .dojo import SUN, THEMES, WHITE, fox, oni, path, valley

# Each base-32 digit is a five-pixel scanline of an original 5x7 alphabet.
ROWS = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-._ #!+/',
                ('ehhvhhh', 'uhhuhhu', 'fgggggf', 'uhhhhhu', 'vgguggv',
                 'vgguggg', 'fggnhhf', 'hhhvhhh', 'v44444v', '71111he', 'hikokih', 'ggggggv',
                 'hrlhhhh', 'hppljjh', 'ehhhhhe', 'uhhuggg', 'ehhhlid', 'uhhukih', 'fgge11u',
                 'v444444', 'hhhhhhe', 'hhhhha4', 'hhhhlrh', 'hha4ahh', 'hha4444', 'v1248gv',
                 'ehjlphe', '4c4444e', 'eh1248v', 'u11e11u', '26aiv22', 'vggu11u', 'egguhhe',
                 'v124888', 'ehhehhe', 'ehhf11e', '000v000', '00000cc', '000000v', '0000000',
                 'aavavaa', '4444404', '004v400', '112448g')))


def glyph(rows):
    parts = []
    for y, row in enumerate(rows):
        bits = f'{int(row, 32):05b}'
        for run in re.finditer('1+', bits):
            parts.append(f'M{run.start()} {y}h{len(run[0])}v1H{run.start()}Z')
    return ''.join(parts)


GLYPHS = {key: glyph(value) for key, value in ROWS.items()}
USER = re.compile(r'[A-Za-z0-9](?:[A-Za-z0-9]|-(?!-)){0,37}[A-Za-z0-9]|[A-Za-z0-9]')
LABEL = re.compile(r'[A-Za-z0-9 ._!+#/-]{1,32}')
PULL = re.compile(r'([A-Za-z0-9-]{1,39})/([A-Za-z0-9_.-]{1,100})#([1-9][0-9]{0,9})')
MOVES = ('QUICK DRAW', 'SKY CUT', 'LAST STRIKE')
DEMO = ('crocodilestick/Calibre-Web-Automated#1870', 'cheaper-inference/OmniRoute#25199',
        'openclaw/openclaw#237446')


def lettering(text, center, top, width, size, color):
    text = text.upper()
    units = 6 * len(text) - 1
    scale = min(size, width / units)
    art = ''.join(f'<path transform="translate({i * 6})" d="{GLYPHS[c]}"/>'
                  for i, c in enumerate(text) if c != ' ')
    left = center - scale * units / 2
    return (f'<g fill="{color}" transform="translate({left:.2f} {top + (size-scale)*3.5:.2f}) '
            f'scale({scale:.4f})">{art}</g>')


def pull_label(ref):
    match = PULL.fullmatch(ref)
    if not match or match[2] in ('.', '..'):
        raise ValueError('expected owner/repository#123')
    repo, number = match[2], match[3]
    limit = 27 - len(number)
    return (repo if len(repo) <= limit else repo[:limit-2] + '..') + ' #' + number


def validate(player, boss, moves):
    if not USER.fullmatch(player):
        raise ValueError('use a GitHub handle, without @')
    if len(moves) != 3 or any(not LABEL.fullmatch(s) or not s.strip() for s in (boss, *moves)):
        raise ValueError('use 1–32 characters per label (A-Z, 0-9, spaces, . _ ! + # / -)')


def hud(loop, hits, names, accent, scarf, template):
    player, boss, *moves = names
    out = path('0 0H1080V75L1030 98H590L540 117 490 98H50L0 75')
    out += path('22 70H456L471 84H40', accent)
    for i, t in enumerate(hits):
        cls = loop.track([(0, 'opacity:1'), (t, 'opacity:1'), (t+.09, 'opacity:0'),
                          (8.15, 'opacity:0'), (8.42, 'opacity:1')])
        out += f'<g class="{cls}">' + path(f'{615+i*148} 70h145l-14 14H{601+i*148}', scarf) + '</g>'
    out += path('478 53L540 5 602 53 540 103', '#322648', SUN, 3)
    out += lettering('VS', 540, 35, 76, 5, SUN)

    def label(i, value, *args):
        content = f'__NAME{i}__' if template else lettering(value, *args)
        return f'<g id="label{i}">{content}</g>'

    out += label(0, player, 244, 18, 420, 5, WHITE) + label(1, boss, 836, 18, 420, 5, WHITE)
    for i, (start, end) in enumerate(((0, 2.1), (2.1, 4.15), (4.15, 6.35), (6.35, 8.25))):
        spans = [(start, end)] if i else [(0, end), (8.25, loop.seconds)]
        cls = loop.windows(spans)
        text = lettering('YOU WIN!', 540, 459, 820, 6, SUN) if i == 3 else label(i+2, moves[i], 540, 459, 820, 6, WHITE)
        marks = ''
        for j in range(3):
            for x in (45 + 23*j, 1035 - 23*j):
                marks += path(f'{x} 469l10 10 -10 10 -10 -10', accent if j <= i else '#493258')
        out += f'<g class="{cls}" opacity="{int(i == 0)}">{marks}{text}</g>'
    return out


def fight(player, boss='MONDAY', theme='ember', moves=MOVES, *, template=False):
    """Return a deterministic SVG. Template markers are used by the offline editor build."""
    validate(player, boss, moves)
    colors = THEMES[theme]
    accent, scarf = colors[-2:]
    loop = Loop(8.6)
    hits = (1.14, 3.13, 5.38)
    defs, background = valley(loop, colors)
    hero = Actor(loop, 'runner', 240, 407, {'ready': fox(accent, scarf), 'cut': fox(accent, scarf, True)})
    enemy = Actor(loop, 'gate', 835, 407, {'guard': oni()})
    for i, t in enumerate(hits):
        hero.pose(t-.21, t+.31, 'cut').ghost(t-.29, t+.05, .065, .26)
        height = (0, 85, 28)[i]
        hero.move.to(t-.63, t-.29, x=-32, sy=.73, r=-8).to(
            t-.29, t, ease_out, x=310, y=-height, sy=1, r=0, arc=height*.65
        ).hit(t, size=3).jump(t+.17, t+.76, 58, x=0, y=0).land(t+.76, .16, .25)
        enemy.move.hit(t).to(t+.14, t+.38, ease_out, x=54 if i < 2 else 420,
                             r=13 if i < 2 else 98, arc=30 if i < 2 else 100)
        if i < 2:
            enemy.move.to(t+.43, t+.87, x=0, r=0)
    enemy.move.to(7.82, 7.83, r=0).to(7.83, 8.46, x=0)
    enemy.flash(*hits)

    def breath(x):
        return loop.track([(i*1.075, f'transform:scaleY({1 if i%2 == 0 else .96})')
                           for i in range(9)], 'ease-in-out', f'transform-origin:{x}px 407px')

    actors = enemy.draw(132, breath(835)) + hero.draw(97, breath(240))
    fx = ''
    for i, (t, y) in enumerate(zip(hits, (310, 225, 282))):
        fx += thrust(loop, t-.07, 548, y+30, 917, y-20, 31, WHITE, accent, time=.22)
        fx += burst(loop, t, 769, y, 9 + i*2, 730, [WHITE, SUN, accent], seed=i)
        fx += ring(loop, t, 769, y, 8, 112+i*18, WHITE, width=7, time=.26)
    overlay = hud(loop, hits, (player, boss, *moves), accent, scarf, template)
    title = '__TITLE__' if template else f'{player} vs {boss} | ' + ' / '.join(moves)
    return svg(1080, 520, title, [loop], background + actors + fx + overlay,
               defs + hero.defs() + enemy.defs())
