"""Builds the fight from my profile: python3 -m examples.boss_fight"""
import pathlib
import random

from hitstop import Loop, save, svg

from . import cast, hall, hits, moves, panels
from .script import HEIGHT, SECONDS, WIDTH


def breathe(small, actors):
    """Everybody sways a little while they wait, each at their own pace."""
    classes = {}
    for i, (who, time) in enumerate((('bug', 2.6), ('joestar', 1.9), ('claude', 2.2), ('codex', 2.5), ('grok', 1.7))):
        a = actors[who]
        wide, tall, lean = (1.01, 1.03, .4) if who == 'bug' else (1.004, 1.026, .7)
        small.rule(f'@keyframes breath{i}{{from{{transform:skewX(-{lean}deg) scale(1,1)}}'
                   f'to{{transform:skewX({lean}deg) scale({wide},{tall})}}}}'
                   f'.breath{i}{{animation:breath{i} {time / 1.6:.2f}s cubic-bezier(.37,0,.63,1) -{i * .37:.2f}s '
                   f'infinite alternate;transform-origin:{a.x}px {a.y}px}}')
        classes[who] = f'breath{i}'
    return classes


def build():
    loop, small = Loop(SECONDS, 'b'), Loop(4, 'i')
    rnd = random.Random(3)
    actors = cast.load(loop)
    camera = moves.play(actors)

    scene = f'<g class="{loop.play(camera, 300, 330)}">'
    scene += hall.space(small) + hall.bug_outside(loop, actors['bug']) + hall.hull(loop, small, rnd)
    breath = breathe(small, actors)
    people = ''
    for who, shadow in (('bug', 205), ('codex', 82), ('joestar', 92), ('grok', 64), ('claude', 78)):  # back to front
        people += actors[who].draw(shadow, breath[who], fade=who == 'bug')
    floor, front = hits.all_hits(loop)
    scene += floor + people + front + hall.suction(loop) + hall.alarm(loop, small)
    scene += hits.all_numbers(loop) + hall.embers(small, rnd) + hits.turn_arrows(loop) + '</g>'

    scene += panels.bug_health(loop) + panels.party_health(loop) + panels.text_box(loop, small)
    scene += panels.white_out(loop, WIDTH, HEIGHT)
    defs = ''.join(a.defs() for a in actors.values()) + panels.CLIP
    return svg(WIDTH, HEIGHT, 'Joestar, Claude, Codex and Grok fight a giant bug', [loop, small], scene, defs)


if __name__ == '__main__':
    save(pathlib.Path(__file__).with_name('fight.svg'), build())
