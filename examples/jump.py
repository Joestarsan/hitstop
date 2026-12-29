"""The smallest thing worth looking at: python3 -m examples.jump"""
import pathlib

from hitstop import Actor, Loop, back, dust, ease_out, save, svg

loop = Loop(3)
box = Actor(loop, 'box', 200, 210, {
    'idle': '<rect x="-35" y="-70" width="70" height="70" rx="10" fill="#ff3b2a"/>',
})

box.move.to(.4, .8, back, sx=1.15, sy=.8)           # wind up
box.move.to(.9, 1.0, ease_out, sx=.88, sy=1.14)     # stretch
box.move.jump(.9, 1.5, 120, x=200)                  # fly
box.move.land(1.5, .3)                              # squash, wobble, settle
box.move.to(2.2, 2.7, x=0)                          # walk back

if __name__ == '__main__':
    floor = '<rect width="600" height="260" fill="#0b1226"/><rect y="204" width="600" height="56" fill="#141d38"/>'
    puffs = dust(loop, 1.5, 400, 208)
    scene = floor + puffs + box.draw(shadow=45, shadow_color='#03060f')
    save(pathlib.Path(__file__).with_name('jump.svg'), svg(600, 260, 'A box jumps', [loop], scene, box.defs()))
