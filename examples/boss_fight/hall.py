"""The cargo bay, and what is outside of it."""
import math
import random

from hitstop import Move, ease_in, lerp, linear
from hitstop.pictures import embed

from .cast import ART
from .script import CREAM, DEEP, FINAL_HIT, HEIGHT, HOLE, RED, TEAL, WIDTH

EVERYWHERE = f'x="-40" y="-40" width="{WIDTH + 80}" height="{HEIGHT + 80}"'  # wider than the frame, the camera moves


def space(small):
    """Stars in depth: near ones are longer and faster, like looking out of a side window."""
    rnd = random.Random(5)
    out = f'<rect {EVERYWHERE} fill="{DEEP}"/>'
    small.rule(f'@keyframes star{{from{{transform:translateX({WIDTH + 60}px)}}to{{transform:translateX(-160px)}}}}')
    small.rule('@keyframes planet{from{transform:translate(150px,14px) rotate(-5deg)}'
               'to{transform:translate(-130px,-10px) rotate(5deg)}}'
               '.planet{animation:planet 32s cubic-bezier(.37,0,.63,1) infinite alternate;transform-origin:540px 200px}')
    out += f'<image class="planet" href="{embed(ART / "planet.webp")}" x="430" y="96" width="250" height="250"/>'
    for _ in range(40):
        near = rnd.random() ** 2
        time = (26 - 21 * near) / 1.5
        y = HEIGHT * rnd.uniform(0, .62)
        out += (f'<line style="animation:star {time:.1f}s linear -{rnd.uniform(0, time):.1f}s infinite" x1="0" '
                f'y1="{y:.0f}" x2="{1 + near * 34:.1f}" y2="{y:.0f}" stroke="{CREAM}" '
                f'stroke-width="{.9 + near * 1.6:.1f}" stroke-linecap="round" opacity="{.35 + near * .55:.2f}"/>')
    return out


def bug_outside(loop, bug, start=28.95, end=31.6):
    """The bug again, very small, tumbling past the window."""
    m = Move(o=0)
    m.to(start, start + .02, linear, o=1).to(start, end, linear, x=560, y=-60, r=900).to(end, end + .02, linear, o=0)
    x, y = 330, 190
    middle = bug.y - bug.poses['hurt'].height / 2
    return (f'<g class="{loop.play(m, x, y, fade=True)}" opacity="0"><use href="#bug{bug.index["hurt"]}" '
            f'transform="translate({x} {y}) scale(0.2) translate({-bug.x} {-middle:.0f})"/></g>')


def hull(loop, small, rnd):
    """The drawn room with small lights on the walls, and the red dark of the last attack."""
    out = (f'<image href="{embed(ART / "hold.webp")}" x="-24" y="-18" width="{WIDTH + 48}" height="{HEIGHT + 36}" '
           f'preserveAspectRatio="xMidYMid slice"/>')
    small.rule('@keyframes lamp{0%,100%{opacity:.08}40%,60%{opacity:.95}}')
    for _ in range(22):
        x = rnd.choice([rnd.uniform(130, 520), rnd.uniform(620, 1080)])
        y = rnd.uniform(150, 300)
        time = rnd.choice([1.1, 1.7, 2.4, 3.3])
        out += (f'<rect style="animation:lamp {time}s ease-in-out -{rnd.uniform(0, time):.2f}s infinite" x="{x:.0f}" '
                f'y="{y:.0f}" width="7" height="3" fill="{RED if x < 600 else TEAL}" opacity=".5"/>')

    dark = loop.track([(0, 'opacity:0'), (22.55, 'opacity:0'), (23.1, 'opacity:.8'), (24.6, 'opacity:.8'),
                       (25.2, 'opacity:0')], 'ease-in-out')
    out += f'<rect class="{dark}" opacity="0" {EVERYWHERE} fill="#43080c"/>'

    x, y, t = 300, 320, FINAL_HIT
    rays = ''
    for a, wide in [(i * .262 + rnd.uniform(-.05, .05), rnd.uniform(.03, .1)) for i in range(24)]:
        rays += (f'<path d="M{x},{y} L{x + 1500 * math.cos(a):.0f},{y + 1500 * math.sin(a):.0f} '
                 f'L{x + 1500 * math.cos(a + wide):.0f},{y + 1500 * math.sin(a + wide):.0f}Z"/>')
    cls = loop.track([(0, 'opacity:0;transform:rotate(0) scale(.6)'),
                      (t - .001, 'opacity:0;transform:rotate(0) scale(.6)'),
                      (t, 'opacity:.6;transform:rotate(0) scale(.8)'),
                      (t + .3, 'opacity:.42;transform:rotate(5deg) scale(1)'),
                      (t + 1.0, 'opacity:0;transform:rotate(11deg) scale(1.1)')],
                     extra=f'transform-origin:{x}px {y}px')
    return out + f'<g class="{cls}" opacity="0" fill="{CREAM}">{rays}</g>'


def suction(loop, start=27.6, end=28.6, count=20):
    """Air rushing out through the hole."""
    rnd = random.Random(31)
    x, y = HOLE
    out = ''
    for i in range(count):
        a = rnd.uniform(-.55, .75)
        far = rnd.uniform(260, 620)
        lasts = rnd.uniform(.3, .5)
        t = lerp(start, end - .2, i / (count - 1))
        frames = [(0, 'opacity:0'), (t - .001, 'opacity:0')]
        for j in range(8):
            k = j / 7
            pull = ease_in(k)
            away = far * (1 - pull)
            frames.append((t + k * lasts, f'opacity:{.75 * math.sin(math.pi * k):.2f};'
                                          f'transform:translate({away * math.cos(a):.0f}px,{away * math.sin(a):.0f}px) '
                                          f'rotate({math.degrees(a):.0f}deg) scaleX({.6 + 1.6 * pull:.2f})'))
        frames.append((t + lasts + .001, 'opacity:0'))
        cls = loop.track(frames, 'linear', f'transform-origin:{x}px {y}px')
        out += f'<rect class="{cls}" opacity="0" x="{x}" y="{y - 1.5}" width="46" height="3" rx="1.5" fill="{CREAM}"/>'
    return out


def alarm(loop, small, until=26.6):
    """A slow red alert that ends with the fight."""
    small.rule('@keyframes alarm{0%,100%{opacity:.1}50%{opacity:1}}')
    cls = loop.track([(0, 'opacity:1'), (until, 'opacity:1'), (until + .8, 'opacity:0'), (31.6, 'opacity:0'),
                      (32, 'opacity:1')])
    return (f'<radialGradient id="alarm" cx=".12" cy=".12" r=".75"><stop offset="0" stop-color="{RED}" '
            f'stop-opacity=".42"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>'
            f'<g class="{cls}"><rect style="animation:alarm 1.8s cubic-bezier(.37,0,.63,1) infinite" {EVERYWHERE} '
            f'fill="url(#alarm)" opacity=".5"/></g>')


def embers(small, rnd):
    small.rule('@keyframes ember{0%{transform:translate(0,40px);opacity:0}20%{opacity:.8}80%{opacity:.5}'
               '100%{transform:translate(40px,-260px);opacity:0}}')
    out = ''
    for _ in range(12):
        time = rnd.uniform(6, 12)
        out += (f'<circle style="animation:ember {time:.1f}s linear -{rnd.uniform(0, time):.1f}s infinite" '
                f'cx="{rnd.uniform(20, 1160):.0f}" cy="{rnd.uniform(300, 480):.0f}" r="{rnd.uniform(1.2, 2.6):.1f}" '
                f'fill="{rnd.choice([RED, CREAM, TEAL])}" opacity="0"/>')
    return out
