"""One clock for the whole scene. Everything that moves becomes a CSS class here."""
from .easing import clamp
from .move import num, thin

BLINK = .0005  # a step this short looks like a hard cut


class Loop:
    """Keyframes that share one length. Times are seconds inside the loop.

    Give every loop in a file its own `name`, it is the prefix of its classes.
    """

    def __init__(self, seconds, name='k'):
        self.seconds = seconds
        self.name = name
        self.css = []
        self.count = 0

    def track(self, frames, ease='linear', extra=''):
        """Raw keyframes: [(time, 'css: value; ...')]. Returns the class to put on an element."""
        self.count += 1
        name = f'{self.name}{self.count}'
        frames = sorted(frames, key=lambda f: f[0])
        if frames[0][0] > 0:
            frames.insert(0, (0, frames[0][1]))
        if frames[-1][0] < self.seconds:
            frames.append((self.seconds, frames[-1][1]))
        body = ''.join(f'{t / self.seconds * 100:.3f}%{{{css}}}' for t, css in frames)
        self.css.append(f'@keyframes {name}{{{body}}}'
                        f'.{name}{{animation:{name} {self.seconds}s {ease} infinite;{extra}}}')
        return name

    def play(self, move, x, y, fade=False):
        """Turn a Move into a class. It turns and squashes around x, y: usually the feet."""
        keys = ('x', 'y', 'r', 'sx', 'sy', 'o') if fade else ('x', 'y', 'r', 'sx', 'sy')
        poses = ((t, move.at(t)) for t in move.times() if t <= self.seconds)
        samples = [(t, [pose[k] for k in keys]) for t, pose in poses]
        frames = []
        for t, v in thin(samples, (.35, .35, .12, .004, .004, .02)):
            css = (f'transform:translate({num(v[0])}px,{num(v[1])}px) rotate({num(v[2], 2)}deg) '
                   f'scale({num(v[3], 3)},{num(v[4], 3)})')
            frames.append((t, css + (f';opacity:{num(clamp(v[5]), 2)}' if fade else '')))
        return self.track(frames, 'linear', f'transform-origin:{num(x)}px {num(y)}px;')

    def windows(self, spans):
        """Visible only during the given (from, to) spans, with hard cuts. Swaps drawn poses."""
        frames = [(0, 'opacity:0')]
        for a, b in spans:
            if a > 0:
                frames.append((a - BLINK, 'opacity:0'))
            frames.append((a, 'opacity:1'))
            if b < self.seconds:
                frames += [(b - BLINK, 'opacity:1'), (b, 'opacity:0')]
            else:
                frames.append((self.seconds, 'opacity:1'))
        if spans and spans[0][0] <= 0:
            frames.pop(0)
        return self.track(frames)

    def show(self, start, end, fade=.001):
        """Visible from start to end, with an optional soft edge."""
        T = self.seconds
        frames = []
        if start > 0:
            frames += [(0, 'opacity:0'), (max(0, start - fade), 'opacity:0')]
        frames += [(start, 'opacity:1'), (end, 'opacity:1')]
        if end < T:
            frames += [(min(T, end + fade), 'opacity:0'), (T, 'opacity:0')]
        return self.track(frames)

    def rule(self, css):
        """Any CSS of your own, for small things that repeat on their own clock."""
        self.css.append(css)
