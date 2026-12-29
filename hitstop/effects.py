"""What makes a hit feel like a hit. Each function returns finished SVG for one moment `t`."""
import math
import random

from .easing import clamp, ease_in, ease_in_out, ease_out, lerp, snap, spring
from .move import FPS, num

BLINK = .0005


def _before(t):
    """Hidden until the moment comes."""
    return [(0, 'opacity:0'), (t - BLINK, 'opacity:0')]


def _origin(x, y):
    return f'transform-origin:{num(x)}px {num(y)}px'


def _outline(edge, width=7):
    return f' stroke="{edge}" stroke-width="{width}" stroke-linejoin="round" paint-order="stroke"' if edge else ''


def slash(loop, t, x, y, radius, start, end, width, fill, edge=None, time=.32, sweep=.13):
    """The trail of a blade, drawn frame by frame. The head runs ahead, the tail catches up.

    start, end  angles in degrees around x, y
    sweep       seconds the head needs for the whole way
    """
    out = []
    for i in range(round(time * FPS)):
        q = i / FPS
        head = lerp(start, end, ease_out(clamp((q + .02) / sweep)))
        tail = lerp(start, end, ease_in_out(clamp((q - .035) / (time - .05))))
        if abs(head - tail) < 3:
            continue
        outer, inner = [], []
        for j in range(19):
            k = j / 18
            a = math.radians(lerp(tail, head, k))
            w = width * math.sin(math.pi * k ** 1.7) * (1 - q / time * .55)
            for side, r in ((outer, radius + w * .45), (inner, radius - w * .55)):
                side.append((x + r * math.cos(a), y + r * math.sin(a)))
        d = 'M' + ' '.join(f'{num(px)},{num(py)}' for px, py in outer + inner[::-1]) + 'Z'
        cls = loop.windows([(t + q, t + q + 1 / FPS)])
        out.append(f'<path class="{cls}" opacity="0" d="{d}" fill="{fill}"{_outline(edge)}/>')
    return ''.join(out)


def thrust(loop, t, x0, y0, x1, y1, width, fill, edge=None, time=.28):
    """A thin blade of light that shoots along a line and closes behind itself."""
    out = []
    length = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length

    def point(along, side):
        return f'{num(x0 + ux * along - uy * side)},{num(y0 + uy * along + ux * side)}'

    for i in range(round(time * FPS)):
        q = i / FPS
        head = length * ease_out(clamp((q + .03) / .1))
        tail = length * ease_in_out(clamp((q - .03) / (time - .04)))
        w = width * (1 - q / time) ** .7
        if head - tail < 6:
            continue
        belly = lerp(tail, head, .72)
        d = f'M{point(tail, 0)} L{point(belly, w / 2)} L{point(head, 0)} L{point(belly, -w / 2)}Z'
        cls = loop.windows([(t + q, t + q + 1 / FPS)])
        out.append(f'<path class="{cls}" opacity="0" d="{d}" fill="{fill}"{_outline(edge)}/>')
    return ''.join(out)


def burst(loop, t, x, y, count, power, colors, size=9, spread=(0, 360), gravity=900, life=.6, seed=1):
    """Shards thrown out of a hit. They spin, slow down, fall and shrink."""
    rnd = random.Random(seed)
    out = []
    for _ in range(count):
        a = math.radians(rnd.uniform(*spread))
        speed = power * rnd.uniform(.45, 1)
        lasts = life * rnd.uniform(.6, 1)
        s = size * rnd.uniform(.6, 1.3)
        spin = rnd.uniform(-540, 540)
        frames = _before(t)
        for j in range(9):
            q = j / 8 * lasts
            dx = speed * math.cos(a) * (1 - math.exp(-3 * q)) / 3
            dy = speed * math.sin(a) * (1 - math.exp(-3 * q)) / 3 + gravity * q * q / 2
            frames.append((t + q, f'opacity:1;transform:translate({num(dx)}px,{num(dy)}px) '
                                  f'rotate({num(spin * q, 0)}deg) scale({num(1 - (j / 8) ** 2, 2)})'))
        frames.append((t + lasts + .001, 'opacity:0'))
        cls = loop.track(frames, 'linear', _origin(x, y))
        d = (f'M{num(x - s * 1.5)},{num(y)} L{num(x)},{num(y - s * .5)} '
             f'L{num(x + s * 1.5)},{num(y)} L{num(x)},{num(y + s * .5)}Z')
        out.append(f'<path class="{cls}" opacity="0" d="{d}" fill="{rnd.choice(colors)}"/>')
    return ''.join(out)


def dust(loop, t, x, y, count=7, width=110, size=15, color='#575057', seed=1, way=0):
    """Puffs that roll away from a landing. `way` pushes them to one side. Draw it behind the feet."""
    rnd = random.Random(seed)
    out = []
    for _ in range(count):
        side = rnd.uniform(-1, 1)
        dx = (side + way) * width * rnd.uniform(.6, 1)
        up = rnd.uniform(8, 30) * (1.2 - abs(side) * .6)
        lasts = rnd.uniform(.45, .75)
        r = size * rnd.uniform(.45, 1.15)
        frames = _before(t)
        for j in range(8):
            k = j / 7
            e = ease_out(k)
            puff = 1.25 * math.sin(math.pi * min(1, k * .82 + .16)) ** .8
            frames.append((t + k * lasts, f'opacity:1;transform:translate({num(dx * e)}px,{num(-up * e)}px) '
                                          f'scale({num(puff, 2)})'))
        frames.append((t + lasts + .001, 'opacity:0'))
        cls = loop.track(frames, 'linear', _origin(x, y))
        out.append(f'<circle class="{cls}" opacity="0" cx="{num(x)}" cy="{num(y)}" r="{num(r)}" fill="{color}"/>')
    return ''.join(out)


def ring(loop, t, x, y, start, end, color, width=10, time=.45, flat=1.0):
    """A shock wave from radius `start` to `end`. `flat` under 1 lays it on the floor."""
    frames = _before(t)
    for j in range(10):
        k = j / 9
        frames.append((t + k * time, f'opacity:{num(1 - k ** 2, 2)};'
                                     f'transform:scale({num(lerp(start, end, snap(k)) / end, 3)});'
                                     f'stroke-width:{num(width * (1 - k) + .5)}'))
    cls = loop.track(frames, 'linear', _origin(x, y))
    return (f'<ellipse class="{cls}" opacity="0" cx="{num(x)}" cy="{num(y)}" rx="{num(end)}" '
            f'ry="{num(end * flat)}" fill="none" stroke="{color}"/>')


def number(loop, t, font, text, size, x, y, fill, edge, time=1.1, rise=46, drift=0):
    """A damage number: slams in, overshoots, hangs, drifts up and fades."""
    d, _ = font.path(text, size, x, y, anchor='middle')
    y -= size * .35
    frames = _before(t)
    for j in range(round(time * 24) + 1):
        q = j / 24
        k = q / time
        scale = 1.0 * (.25 + .75 * spring(clamp(q / .5), 1.6, 6))
        tilt = -6 * math.exp(-6 * q) * math.cos(q * 22)
        frames.append((t + q, f'opacity:{num(clamp((1 - k) / .22), 2)};'
                              f'transform:translate({num(drift * ease_out(k))}px,{num(-rise * ease_out(k))}px) '
                              f'rotate({num(tilt, 1)}deg) scale({num(scale, 3)})'))
    frames.append((min(loop.seconds, t + time + .001), 'opacity:0'))
    cls = loop.track(frames, 'linear', _origin(x, y))
    return f'<path class="{cls}" opacity="0" d="{d}" fill="{fill}"{_outline(edge, round(size * .16))}/>'


def gather(loop, start, end, x, y, count, color, seed=1, far=150):
    """Sparks pulled into a point while a big move charges."""
    rnd = random.Random(seed)
    out = []
    for i in range(count):
        a = rnd.uniform(0, 2 * math.pi)
        away = far * rnd.uniform(.6, 1.2)
        lasts = rnd.uniform(.22, .36)
        t = lerp(start, end - lasts, i / max(1, count - 1))
        frames = _before(t)
        for j in range(7):
            left = 1 - ease_in(j / 6)
            frames.append((t + j / 6 * lasts, f'opacity:{num(min(1, j / 2), 2)};transform:translate('
                                              f'{num(away * math.cos(a) * left)}px,{num(away * math.sin(a) * left)}px) '
                                              f'rotate({num(math.degrees(a), 0)}deg) scale({num(1.3 - j / 6, 2)},1)'))
        frames.append((t + lasts + .001, 'opacity:0'))
        cls = loop.track(frames, 'linear', _origin(x, y))
        out.append(f'<rect class="{cls}" opacity="0" x="{num(x - 11)}" y="{num(y - 1.7)}" '
                   f'width="22" height="3.4" rx="1.7" fill="{color}"/>')
    return ''.join(out)
