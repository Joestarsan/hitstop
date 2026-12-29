"""One thing moving over time: where it is, how it is turned, how it is squashed."""
import math

from .easing import clamp, ease_in_out, ease_out, lerp, spring, throw

FPS = 40


class Move:
    """A pose made of numbers, changed by steps on a timeline.

    x, y    shift in pixels (y grows downwards)
    r       turn in degrees
    sx, sy  stretch
    o       opacity

    Every step eases from wherever the previous one stopped, so you only say
    where things go, never where they came from.
    """
    REST = dict(x=0, y=0, r=0, sx=1, sy=1, o=1)

    def __init__(self, **start):
        self.start = {**self.REST, **start}
        self.steps = []
        self.shakes = []

    def to(self, start, end, ease=ease_in_out, arc=0, **pose):
        """Go to `pose` between two moments. `arc` lifts the path in the middle, like a throw."""
        unknown = set(pose) - set(self.REST)
        if unknown:
            raise ValueError(f'a pose has {", ".join(self.REST)}, not {", ".join(sorted(unknown))}')
        self.steps.append((start, end, ease, arc, pose))
        self.steps.sort(key=lambda step: step[0])
        return self

    def wobble(self, start, end, key, size, hz, fade=True):
        """Shake one number on top of everything else. With `fade` it dies out by itself."""
        self.shakes.append((start, end, key, size, hz, fade))
        return self

    def jump(self, start, end, height, **pose):
        """Fly to `pose` in an arc."""
        return self.to(start, end, throw, arc=height, **pose)

    def land(self, t, hard=.18, settle=.42):
        """Squash on touchdown, then wobble back into shape."""
        self.to(t, t + .07, ease_out, sx=1 + hard * .8, sy=1 - hard)
        return self.to(t + .07, t + .07 + settle, spring, sx=1, sy=1)

    def hit(self, t, hold=.13, size=8, hz=24):
        """The hit-stop: tremble on the spot for a moment. Start the knockback after it."""
        return self.wobble(t, t + hold, 'x', size, hz, fade=False)

    def at(self, t):
        """The pose at one moment."""
        pose = dict(self.start)
        for start, end, ease, arc, target in self.steps:
            if t < start:
                break
            k = clamp((t - start) / (end - start)) if end > start else 1.0
            eased = ease(k)
            for key, value in target.items():
                pose[key] = lerp(pose[key], value, eased)
            if arc and k < 1:
                pose['y'] -= arc * 4 * k * (1 - k)
        for start, end, key, size, hz, fade in self.shakes:
            if start <= t < end:
                left = (1 - (t - start) / (end - start)) ** 1.5 if fade else 1
                pose[key] += size * math.sin((t - start) * hz * 2 * math.pi) * left
        return pose

    def times(self):
        """The moments worth sampling: only while something moves."""
        out = {0.0}
        for start, end, *_ in self.steps + self.shakes:
            n = max(1, round((end - start) * FPS))
            out.add(round(max(0, start - .0005), 4))
            out |= {round(start + (end - start) * i / n, 4) for i in range(n + 1)}
        return sorted(out)


def thin(samples, tolerance):
    """Drop samples that a straight line already hits (Ramer-Douglas-Peucker over time).

    samples    [(time, [numbers])]
    tolerance  how far off each number may be
    """
    keep = {0, len(samples) - 1}
    stack = [(0, len(samples) - 1)]
    while stack:
        a, b = stack.pop()
        (t0, first), (t1, last) = samples[a], samples[b]
        worst, where = 0, None
        for i in range(a + 1, b):
            t, values = samples[i]
            k = (t - t0) / ((t1 - t0) or 1)
            off = max(abs(v - lerp(p, q, k)) / tol for v, p, q, tol in zip(values, first, last, tolerance))
            if off > worst:
                worst, where = off, i
        if worst > 1:
            keep.add(where)
            stack += [(a, where), (where, b)]
    return [samples[i] for i in sorted(keep)]


def num(v, digits=1):
    """A number as short as it can be in the file: 12.50 is 12.5, -0.0 is 0."""
    s = f'{v:.{digits}f}'
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s
