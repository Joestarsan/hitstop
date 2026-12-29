"""Health bars and the text box."""
from hitstop import Move, ease_out

from .script import (BUG_HITS, CLAUDE_HITS, CREAM, FINAL_HIT, FIRST_FINDING, GOLD, GROK_LANDS, INK, LINES, PANEL, PIXEL,
                     RED, SECOND_FINDING, TEAL, TURNS)

NAMES = {'CLAUDE': '#ff8a4c', 'CODEX': TEAL, 'BUG': RED, 'GROK': '#c9c3b8', 'JOESTAR': GOLD}
BOX_X, BOX_Y, BOX_WIDTH, BOX_HEIGHT = 24, 498, 1152, 120
CLIP = (f'<clipPath id="box"><rect x="{BOX_X + 6}" y="{BOX_Y + 6}" width="{BOX_WIDTH - 14}" '
        f'height="{BOX_HEIGHT - 12}"/></clipPath>')


def panel(x, y, w, h, corner=12):
    d = f'M{x + corner},{y} H{x + w} V{y + h - corner} L{x + w - corner},{y + h} H{x} V{y + corner}Z'
    return (f'<path d="{d}" fill="{INK}" opacity=".9" transform="translate(5,6)"/>'
            f'<path d="{d}" fill="{PANEL}" stroke="{CREAM}" stroke-width="3"/>')


def word(text, size, x, y, color=CREAM, anchor='start'):
    return f'<path d="{PIXEL.path(text, size, x, y, anchor=anchor)[0]}" fill="{color}"/>'


def bug_health(loop):
    """Two bars: the red one drops at once, the pale one behind it catches up. That gap is the hit."""
    left_after = [(CLAUDE_HITS, .68), (FIRST_FINDING, .56), (SECOND_FINDING, .44), (FINAL_HIT, 0)]

    def bar(color, lag, time, *ease):
        m = Move(sx=0).to(.6, 1.5, sx=1)
        for t, left in left_after:
            m.to(t + lag, t + lag + time, *ease, sx=left)
        return f'<rect class="{loop.play(m, 44, 73)}" x="44" y="66" width="360" height="14" fill="{color}"/>'

    jolt = Move()
    for t, size in ((CLAUDE_HITS, 5), (FIRST_FINDING, 3), (SECOND_FINDING, 3), (FINAL_HIT, 12)):
        jolt.wobble(t, t + .3, 'x', size, 15)
    return (f'<g class="{loop.play(jolt, 224, 60)}">' + panel(24, 22, 400, 74) + word('BUG', 20, 44, 56, RED)
            + word('Lv.99', 17, 404, 54, CREAM, 'end') + '<rect x="44" y="66" width="360" height="14" fill="#2a1014"/>'
            + bar(CREAM, .45, .5) + bar(RED, 0, .16, ease_out) + '</g>')


def party_health(loop):
    x, y = 846, 22
    out = panel(x, y, 330, 118)
    for i, (who, left) in enumerate((('JOESTAR', .62), ('CLAUDE', .8), ('CODEX', .84), ('GROK', .9))):
        row = y + 32 + i * 24
        hurt, healed = BUG_HITS + i * .045, GROK_LANDS + .1 + i * .09
        m = Move().to(hurt, BUG_HITS + .25 + i * .045, ease_out, sx=left).to(healed, GROK_LANDS + .7 + i * .09, sx=1)
        start, end = TURNS[who]
        lit = loop.track([(0, 'opacity:0'), (start, 'opacity:0'), (start + .2, 'opacity:1'), (end - .2, 'opacity:1'),
                          (end, 'opacity:0')], 'ease-in-out')
        out += (f'<rect class="{lit}" opacity="0" x="{x + 8}" y="{row - 18}" width="314" height="23" fill="{CREAM}" '
                f'fill-opacity=".16"/>' + word(who, 17, x + 20, row + 1)
                + f'<rect x="{x + 160}" y="{row - 13}" width="150" height="10" fill="#12302e"/>'
                  f'<rect class="{loop.play(m, x + 160, row)}" x="{x + 160}" y="{row - 13}" width="150" height="10" '
                  f'fill="{TEAL}"/>')
    return out


def text_box(loop, small):
    """Two lines at a time. A cover in the colour of the box slides off letter by letter."""
    size, per_letter = 31, .032
    out = panel(BOX_X, BOX_Y, BOX_WIDTH, BOX_HEIGHT)
    x = BOX_X + 28
    for i, (t, first, second) in enumerate(LINES):
        end = LINES[i + 1][0] - .05 if i + 1 < len(LINES) else 31.0
        lines = ''
        for row, (text, y) in enumerate(((first, BOX_Y + 52), (second, BOX_Y + 100))):
            n = len(text)
            start = t + .15 + (len(first) * per_letter + .25 if row else 0)
            name = text.split(' ')[0]
            if name in NAMES:
                lines += word(name, size, x, y, NAMES[name]) + word(text[len(name):], size, x + len(name) * size, y)
            else:
                lines += word(text, size, x, y)
            gone = f'transform:translateX({n * size + 6}px)'
            cls = loop.track([(0, 'transform:translateX(0)'),
                              (start, f'transform:translateX(0);animation-timing-function:steps({n})'),
                              (start + n * per_letter, gone), (min(loop.seconds, end + .04), gone)])
            lines += (f'<g clip-path="url(#box)"><rect class="{cls} cover" x="{x - 2}" y="{y - size - 3}" '
                      f'width="{n * size + 8}" height="{size + 10}" fill="{PANEL}"/></g>')
        out += f'<g class="{loop.show(t, end)}" opacity="{1 if i == 0 else 0}">{lines}</g>'
    small.rule('@keyframes next{0%,100%{transform:translateY(-3px)}50%{transform:translateY(4px)}}'
               '.next{animation:next 1s ease-in-out infinite}'
               '@media(prefers-reduced-motion:reduce){.cover{opacity:0}}')
    return out + (f'<path class="next" d="M{BOX_X + BOX_WIDTH - 44},{BOX_Y + 90} h20 l-10,13Z" fill="{CREAM}"/>')


def white_out(loop, width, height):
    """One bright frame on the final hit."""
    t = FINAL_HIT
    cls = loop.track([(0, 'opacity:0'), (t - .001, 'opacity:0'), (t, 'opacity:.9'), (t + .05, 'opacity:.8'),
                      (t + .3, 'opacity:0')])
    return f'<rect class="{cls}" opacity="0" width="{width}" height="{height}" fill="{CREAM}"/>'
