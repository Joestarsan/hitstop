"""Sparks, blades, dust and damage numbers. All of them hang on the moments in script.py."""
from hitstop import burst, dust, gather, number, ring, slash, spring, thrust

from .script import (BUG_HITS, CLAUDE_HITS, COMIC, CREAM, FEET, FINAL_HIT, FIRST_FINDING, GOLD, GROK_LANDS, INK, RED,
                     SECOND_FINDING, TEAL, TURNS)

SPARKS = [CREAM, RED, GOLD]


def crosshair(loop, x, y, t):
    """Spins in, locks on, and lets go later."""
    frames = [(0, 'opacity:0'), (t - .22, 'opacity:0;transform:rotate(140deg) scale(3)')]
    for i in range(1, 17):
        left = 1 - spring(i / 16, 1.2, 6)
        frames.append((t - .22 + i / 16 * .55, f'opacity:{min(1, i / 4):.2f};transform:rotate({140 * left:.1f}deg) '
                                               f'scale({1 + 2 * left:.3f})'))
    frames += [(16.0, 'opacity:1;transform:rotate(0) scale(1)'), (16.18, 'opacity:0;transform:rotate(40deg) scale(.3)')]
    cls = loop.track(frames, 'linear', f'transform-origin:{x}px {y}px')
    return (f'<g class="{cls}" opacity="0" fill="none"><circle cx="{x}" cy="{y}" r="40" stroke="{INK}" '
            f'stroke-width="13"/><circle cx="{x}" cy="{y}" r="40" stroke="{TEAL}" stroke-width="6"/>'
            f'<path d="M{x - 56},{y} h24 M{x + 32},{y} h24 M{x},{y - 56} v24 M{x},{y + 32} v24" stroke="{TEAL}" '
            f'stroke-width="6"/></g>')


def beam(loop):
    """The light from Codex's magnifying glass."""
    cls = loop.track([(0, 'opacity:0;transform:scale(.05,.3)'), (14.42, 'opacity:0;transform:scale(.05,.3)'),
                      (14.5, 'opacity:.8;transform:scale(.7,.7)'), (14.64, 'opacity:.75;transform:scale(1,1.06)'),
                      (14.76, 'opacity:.6;transform:scale(1,1)'),
                      (15.1, 'opacity:.75;transform:scale(1,1.05) rotate(-1.4deg)'),
                      (15.45, 'opacity:.55;transform:scale(1,1) rotate(1deg)'),
                      (15.72, 'opacity:.6;transform:scale(1,.9)'), (15.88, 'opacity:0;transform:scale(1,.05)')],
                     'ease-in-out', 'transform-origin:729px 280px')
    return (f'<linearGradient id="beam" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{TEAL}" '
            f'stop-opacity=".85"/><stop offset="1" stop-color="{TEAL}" stop-opacity=".12"/></linearGradient>'
            f'<path class="{cls}" opacity="0" d="M729,254 L300,176 Q262,270 296,372 L729,308Z" fill="url(#beam)"/>')


def all_hits(loop):
    """Returns (behind the feet, in front of everybody)."""
    floor, front = [], []

    def puff(t, x, y, count, width, size, **more):
        floor.append(dust(loop, t, x, y, count, width, size, **more))

    # the bug lands
    puff(.54, 221, 458, 10, 250, 24, seed=1)
    front.append(ring(loop, .54, 221, 458, 40, 330, CREAM, 6, .5, .13))

    t = CLAUDE_HITS
    puff(5.02, 800, 464, 5, 60, 12, way=.9, seed=2)
    puff(5.26, 742, 464, 4, 46, 11, way=.9, seed=3)
    front.append(thrust(loop, t - .03, 575, 404, 170, 380, 34, CREAM, INK))
    front.append(ring(loop, t, 372, 392, 16, 120, GOLD, 13))
    front.append(burst(loop, t, 372, 392, 16, 900, SPARKS, 10, (120, 300), seed=4))
    puff(6.67, 772, 466, 6, 80, 13, seed=5)

    t = BUG_HITS
    for i, (shift, radius) in enumerate(((0, 128), (44, 136), (88, 128))):  # three claws
        front.append(slash(loop, t - .05 + i * .035, 470 + shift, 330, radius, -72, 62, 30, CREAM, INK, .3))
    front.append(burst(loop, t, 590, 350, 14, 800, SPARKS, 10, (-80, 60), seed=6))
    puff(t, 420, 460, 7, 120, 17, seed=7, way=.4)
    puff(11.22, 221, 458, 7, 190, 18, seed=8)

    front.append(beam(loop))
    for x, y, t in ((330, 252, FIRST_FINDING), (212, 322, SECOND_FINDING)):
        front.append(crosshair(loop, x, y, t))
        front.append(burst(loop, t, x, y, 8, 620, [TEAL, CREAM], 8, seed=int(t * 10)))

    puff(18.5, 1096, 462, 6, 70, 12, seed=9)
    for i in range(3):  # the scan
        front.append(ring(loop, 18.86 + i * .2, 1036, 214, 10, 150, CREAM, 6, .6))
    puff(GROK_LANDS + .01, 1080, 462, 7, 90, 14, seed=10)

    t = FINAL_HIT
    front.append(gather(loop, 22.6, 23.16, 690, 300, 22, GOLD, 11))
    puff(23.2, 612, 456, 9, 120, 16, seed=12, way=.3)
    front.append(ring(loop, 23.2, 612, 456, 20, 170, CREAM, 6, .4, .14))
    front.append(slash(loop, t - .1, 392, 292, 206, -48, -238, 92, CREAM, INK, .42, .12))
    front.append(slash(loop, t - .07, 392, 292, 178, -40, -232, 44, RED, None, .36, .12))
    front.append(burst(loop, t, 300, 330, 30, 1500, SPARKS + [TEAL], 14, (-200, 20), 1300, .95, 13))
    front.append(ring(loop, t, 300, 330, 30, 330, CREAM, 20, .5))
    front.append(ring(loop, t + .3, 426, 456, 30, 260, CREAM, 8, .5, .13))
    puff(t + .3, 426, 456, 10, 190, 20, seed=14)
    puff(25.73, 586, 456, 6, 90, 13, seed=15)
    puff(26.57, 221, 458, 10, 240, 22, seed=16)
    return ''.join(floor), ''.join(front)


def all_numbers(loop):
    def say(t, text, x, y, size, color, time=1.1, rise=46, drift=0):
        return number(loop, t, COMIC, text, size, x, y, color, INK, time, rise, drift)

    out = say(CLAUDE_HITS + .02, '-32', 270, 222, 78, CREAM, drift=-14)
    out += say(FIRST_FINDING, '-12', 356, 196, 62, TEAL, 1.0)
    out += say(SECOND_FINDING, '-12', 200, 260, 62, TEAL, 1.0)
    out += say(BUG_HITS + .02, '-21', 640, 206, 70, RED, drift=20)
    out += say(FINAL_HIT + .04, '-9999', 318, 284, 150, CREAM, 1.9, 30)
    for i, (who, y) in enumerate((('joestar', 212), ('claude', 306), ('codex', 224), ('grok', 330))):
        out += say(GROK_LANDS + .08 + i * .09, '+5', FEET[who][0], y, 48, TEAL, 1.2)
    return out + say(28.75, '+1 TEST', 232, 356, 96, TEAL, 2.3, 40)


def turn_arrows(loop):
    """The small arrow over whoever goes next."""
    out = ''
    for who, tall, until in (('CLAUDE', 176, 4.9), ('CODEX', 236, 14.0), ('GROK', 146, 18.4), ('JOESTAR', 262, 23.1)):
        start = TURNS[who][0]
        x, y = FEET[who.lower()]
        x, y = x + (6 if who == 'JOESTAR' else 14), y - tall
        frames = [(0, 'opacity:0'), (start, 'opacity:0;transform:translateY(-22px)')]
        for i in range(1, 16):
            drop = -22 * (1 - spring(i / 15, 1.5, 5))
            frames.append((start + i * .02, f'opacity:{min(1, i / 4):.2f};transform:translateY({drop:.1f}px)'))
        frames += [(until, 'opacity:1;transform:translateY(0)'), (until + .1, 'opacity:0;transform:translateY(-10px)')]
        out += (f'<path class="{loop.track(frames)}" opacity="0" d="M{x - 11},{y} h22 l-11,15Z" fill="{CREAM}" '
                f'stroke="{INK}" stroke-width="3"/>')
    return out
