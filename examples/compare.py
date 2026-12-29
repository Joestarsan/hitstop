"""The same attack twice: once with plain easing, once with everything. python3 -m examples.compare"""
import pathlib

from hitstop import (Actor, Font, Loop, Move, back, burst, dust, ease_in, ease_out, number, ring, save, slash, snap,
                     svg)

CREAM, RED, TEAL, INK, NIGHT = '#fdecd0', '#ff3b2a', '#3fd0ae', '#03060f', '#0b1226'
WIDTH, HEIGHT, FLOOR, HALF = 1200, 400, 318, 600
START, HIT, HOME = .9, 1.3, 2.3  # both sides leave, connect and walk home at the same moments
FONT = Font(pathlib.Path(__file__).with_name('fonts') / 'Bangers-Regular.woff2')

BLADE = (f'<g transform="translate(34 -40) rotate({{turn}})"><path d="M-4,8 V-66 L4,-78 L12,-66 V8Z" fill="{CREAM}"/>'
         f'<path d="M-14,8 H22 V15 H-14Z" fill="#c98b2e"/></g>')


def knight(turn, eyes):
    return (BLADE.format(turn=turn) + f'<rect x="-40" y="-84" width="80" height="84" rx="12" fill="{RED}"/>'
            f'<rect x="-6" y="-62" width="46" height="20" rx="4" fill="{INK}"/>{eyes}')


def slime(eyes):
    return (f'<path d="M-58,0 C-66,-70 -34,-96 0,-96 S66,-70 58,0Z" fill="{TEAL}"/>'
            f'<path d="M-36,-58 C-30,-76 -16,-82 -4,-82" stroke="{CREAM}" stroke-width="7" stroke-linecap="round" '
            f'fill="none" opacity=".7"/>{eyes}')


KNIGHT = {
    'idle': knight(24, f'<path d="M6,-52 h10 M24,-52 h10" stroke="{CREAM}" stroke-width="7"/>'),
    'raise': knight(-38, f'<path d="M6,-54 l10,4 M34,-54 l-10,4" stroke="{CREAM}" stroke-width="6"/>'),
    'cut': knight(104, f'<path d="M6,-54 l10,4 M34,-54 l-10,4" stroke="{CREAM}" stroke-width="6"/>'),
}
SLIME = {
    'idle': slime(f'<circle cx="-26" cy="-42" r="7" fill="{INK}"/><circle cx="6" cy="-42" r="7" fill="{INK}"/>'),
    'hurt': slime(f'<path d="M-34,-50 l14,14 m0,-14 l-14,14 M0,-50 l14,14 m0,-14 l-14,14" stroke="{INK}" '
                  f'stroke-width="6" stroke-linecap="round"/>'),
}


def plain(loop):
    """Nothing here is wrong. It goes there, it hits, it comes back."""
    hero, foe = Actor(loop, 'a', 150, FLOOR, KNIGHT), Actor(loop, 'b', 440, FLOOR, SLIME)
    hero.move.to(START, HIT, x=180).to(HOME, HOME + .6, x=0)
    foe.move.to(HIT, HIT + .4, x=60).to(HOME, HOME + .6, x=0)
    hero.pose(HIT, HOME, 'cut')
    foe.pose(HIT, HOME, 'hurt')
    return foe.draw(62) + hero.draw(48), hero.defs() + foe.defs(), Move()


def juicy(loop):
    hero, foe, camera = Actor(loop, 'c', 150, FLOOR, KNIGHT), Actor(loop, 'd', 440, FLOOR, SLIME), Move()
    m = hero.move
    m.to(START - .5, START - .1, back, x=-34, r=-6, sx=1.08, sy=.92)              # wind up
    m.to(START, HIT, ease_in, arc=60, x=180, r=4, sx=1.06, sy=.97)                # dash
    m.hit(HIT, .13, 3)                                                            # hold it
    m.to(HIT + .13, HIT + .3, ease_out, x=196, r=0, sx=1, sy=1).land(HIT + .3, .12)
    m.jump(HOME, HOME + .5, 90, x=0).land(HOME + .5)                              # hop home
    hero.pose(START - .5, HIT, 'raise').pose(HIT, HOME, 'cut')
    hero.ghost(START, HIT + .1, .04, .35).ghost(START, HIT + .1, .08, .18)

    m = foe.move
    m.hit(HIT, .13, 9)                                                            # hold it here too
    m.to(HIT + .13, HIT + .45, snap, arc=34, x=66, r=16).to(HIT + .28, HIT + .46, r=0)
    m.land(HIT + .46, .24, .7).to(HOME, HOME + .6, x=0)
    foe.pose(HIT, HOME, 'hurt').flash(HIT)

    camera.wobble(HIT, HIT + .45, 'x', 11, 13).wobble(HIT, HIT + .45, 'y', 8, 17)
    x, y = 408, FLOOR - 52
    front = slash(loop, HIT - .06, 330, y, 104, -100, 62, 46, CREAM, INK)
    front += ring(loop, HIT, x, y, 14, 130, CREAM, 14) + burst(loop, HIT, x, y, 18, 900, [CREAM, RED, '#ffd166'], 10)
    front += number(loop, HIT + .02, FONT, '-32', 92, 452, 158, CREAM, INK, 1.2)
    puffs = dust(loop, START, 130, FLOOR - 2, 6, 60, 13, way=-.8) + dust(loop, HIT + .46, 506, FLOOR - 2, 8, 110, 16)
    puffs += dust(loop, HOME + .5, 150, FLOOR - 2, 7, 90, 14)
    return puffs + foe.draw(62) + hero.draw(48) + front, hero.defs() + foe.defs(), camera


def build():
    loop = Loop(4)
    scene = defs = ''
    for i, (label, side) in enumerate((('plain easing', plain), ('hitstop', juicy))):
        body, drawings, camera = side(loop)
        defs += drawings + f'<clipPath id="half{i}"><rect width="{HALF}" height="{HEIGHT}"/></clipPath>'
        name, _ = FONT.path(label, 34, HALF / 2, 52, track=2, anchor='middle')
        scene += (f'<g transform="translate({i * HALF} 0)"><g clip-path="url(#half{i})">'
                  f'<rect width="{HALF}" height="{HEIGHT}" fill="{NIGHT}"/>'
                  f'<g class="{loop.play(camera, HALF / 2, FLOOR)}">'
                  f'<rect x="-40" y="{FLOOR - 10}" width="{HALF + 80}" height="140" fill="#141d38"/>{body}</g>'
                  f'<path d="{name}" fill="{CREAM}" opacity="{.95 if i else .55}"/></g></g>')
    scene += f'<rect x="{HALF - 2}" width="4" height="{HEIGHT}" fill="{INK}"/>'
    return svg(WIDTH, HEIGHT, 'The same attack with plain easing and with hitstop', [loop], scene, defs)


if __name__ == '__main__':
    save(pathlib.Path(__file__).with_name('compare.svg'), build())
