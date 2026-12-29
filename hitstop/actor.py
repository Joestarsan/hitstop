"""A character: one path of motion, many drawn poses, ghosts behind it and a shadow below."""
from typing import NamedTuple

from .easing import clamp
from .move import Move, num, thin


class Picture(NamedTuple):
    """One drawn pose. `foot` says where the feet are, 0 is the left edge and 1 the right."""
    href: str
    width: float
    height: float
    foot: float = .5


class Actor:
    """Stands with its feet at x, y.

    poses is {name: drawing}. The first one is the idle pose, it shows whenever no other is set.
    A drawing is a Picture, or a string of SVG drawn around the feet at 0, 0.
    """

    def __init__(self, loop, name, x, y, poses):
        self.loop, self.name, self.x, self.y, self.poses = loop, name, x, y, poses
        self.index = {pose: i for i, pose in enumerate(poses)}
        self.move = Move()
        self.spans = []
        self.ghosts = []
        self.flashes = []

    def pose(self, start, end, name):
        """Show another drawing for a while."""
        self.spans.append((start, end, self.index[name]))
        return self

    def ghost(self, start, end, lag, opacity):
        """A faded copy that follows `lag` seconds behind. Two or three of them make a trail."""
        self.ghosts.append((start, end, lag, opacity))
        return self

    def flash(self, *times):
        """Turn almost white for a blink, at every hit taken."""
        self.flashes += times
        return self

    def defs(self):
        """The drawings, stored once. Put this inside <defs>."""
        out = ''
        for i, p in enumerate(self.poses.values()):
            if isinstance(p, str):
                out += f'<g id="{self.name}{i}" transform="translate({num(self.x)} {num(self.y)})">{p}</g>'
            else:
                out += (f'<image id="{self.name}{i}" href="{p.href}" x="{num(self.x - p.foot * p.width)}" '
                        f'y="{num(self.y - p.height)}" width="{num(p.width)}" height="{num(p.height)}"/>')
        return out

    def _idle(self, spans):
        """The gaps between poses."""
        gaps, t = [], 0
        for start, end, index in spans:
            if start < t - 1e-6:
                raise ValueError(f'{self.name}: {list(self.poses)[index]!r} starts at {start}, the pose before it ends at {t}')
            if start > t + 1e-6:
                gaps.append((t, start))
            t = end
        if t < self.loop.seconds:
            gaps.append((t, self.loop.seconds))
        return gaps

    def _shadow(self, radius, fade, color):
        """Shrinks and pales as the feet leave the ground."""
        samples = []
        for t in self.move.times():
            now = self.move.at(t)
            samples.append((t, [now['x'], clamp(1 + now['y'] / 420), now['o'] if fade else 1]))
        frames = [(t, f'transform:translate({num(x)}px,0) scale({num(.35 + .65 * near, 2)});'
                      f'opacity:{num(.62 * near * o, 2)}')
                  for t, (x, near, o) in thin(samples, (.6, .02, .03))]
        cls = self.loop.track(frames, 'linear', f'transform-origin:{num(self.x)}px {num(self.y)}px')
        return (f'<ellipse class="{cls}" cx="{num(self.x)}" cy="{num(self.y - 3)}" rx="{radius}" '
                f'ry="{num(radius * .1)}" fill="{color}" opacity=".62"/>')

    def _trail(self, moving, by_pose):
        out = ''
        for start, end, lag, opacity in self.ghosts:
            inner = ''
            for i, spans in by_pose.items():
                seen = [(max(start, a), min(end, b)) for a, b in spans if min(end, b) > max(start, a)]
                if seen:
                    inner += (f'<use class="{self.loop.windows(seen)}" style="animation-delay:{lag}s" '
                              f'opacity="0" href="#{self.name}{i}"/>')
            out += (f'<g opacity="{opacity}"><g class="{moving}" style="animation-delay:{lag}s">'
                    f'{inner}</g></g>')
        return out

    def draw(self, shadow=70, breath='', fade=False, shadow_color='#03060f'):
        """The finished character. `breath` is a class for the idle drawing, `fade` lets `o` work."""
        spans = sorted(self.spans)
        idle = self._idle(spans)
        by_pose = {}
        for start, end, i in spans:
            by_pose.setdefault(i, []).append((start, end))

        moving = self.loop.play(self.move, self.x, self.y, fade)
        behind = self._shadow(shadow, fade, shadow_color) + self._trail(moving, by_pose)
        body = f'<g class="{self.loop.windows(idle)}"><use class="{breath}" href="#{self.name}0"/></g>'
        for i, seen in by_pose.items():
            body += f'<use class="{self.loop.windows(seen)}" opacity="0" href="#{self.name}{i}"/>'
        if self.flashes:
            frames = [(0, 'filter:brightness(1)')]
            for t in self.flashes:
                frames += [(t - .001, 'filter:brightness(1)'),
                           (t, 'filter:brightness(3.4) saturate(.2)'),
                           (t + .06, 'filter:brightness(2.6) saturate(.4)'),
                           (t + .2, 'filter:brightness(1)')]
            body = f'<g class="{self.loop.track(frames)}">{body}</g>'
        return behind + f'<g class="{moving}">{body}</g>'
