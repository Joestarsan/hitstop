"""The choreography. One function per turn, in the order you see them."""
import math

from hitstop import Move, back, ease_in, ease_in_out, ease_out, lerp, linear, snap

from .script import BUG_HITS, CLAUDE_HITS, FEET, FINAL_HIT, FIRST_FINDING, GROK_LANDS, HOLE, SECOND_FINDING


def shake(camera, t, size, time=.42):
    camera.wobble(t, t + time, 'x', size, 13)
    camera.wobble(t, t + time, 'y', size * .7, 17)
    camera.wobble(t, t + time, 'r', size * .035, 11)


def bug_comes_in(bug, camera):
    m = bug.move
    m.start.update(x=HOLE[0] - 330, y=HOLE[1] - 380, sx=.42, sy=.42, r=-14, o=0)
    m.to(.1, .14, linear, o=1)
    m.to(.12, .52, linear, arc=70, x=0, y=0, sx=1, sy=1, r=0)
    m.land(.52, .2, .5)
    shake(camera, .52, 9)
    m.to(1.0, 1.25, back, sx=1.05, sy=1.06, x=8)
    m.wobble(1.2, 2.0, 'r', .9, 13)
    m.to(2.0, 2.4, x=0, sx=1, sy=1)
    bug.pose(.0, .5, 'leap').pose(1.05, 2.1, 'roar')


def claude_writes(claude, bug, camera):
    t = CLAUDE_HITS
    m = claude.move
    m.to(4.5, 4.86, back, x=30, r=5, sx=1.05, sy=.95)                       # wind-up
    m.to(4.98, 5.24, ease_in, arc=16, x=-34, r=-3, sx=1, sy=1)              # push off
    m.to(5.24, 5.48, linear, arc=13, x=-172)                                # sprint
    m.to(5.48, t, ease_out, x=-262, sx=1.13, sy=.92, r=0)                   # lance out
    m.hit(t, .12, 3, 26)
    m.to(t + .12, t + .4, ease_out, x=-276, sx=1, sy=1)
    m.jump(6.06, 6.66, 120, x=0)                                            # hop back home
    m.land(6.66)
    claude.pose(4.5, 4.98, 'windup').pose(4.98, 5.48, 'sprint').pose(5.48, 6.06, 'lance').pose(6.06, 7.15, 'hop')
    claude.ghost(5.02, t + .05, .04, .36).ghost(5.02, t + .05, .08, .18)

    bug.move.hit(t, .13, 8)
    bug.move.to(t + .12, t + .42, snap, x=-44, r=-5).to(t + .5, t + 1.05, x=0, r=0)
    bug.pose(t, t + .62, 'hurt').flash(t)
    shake(camera, t, 7, .35)
    camera.to(4.9, 5.5, sx=1.03, sy=1.03, x=8).to(6.0, 6.7, sx=1, sy=1, x=0)


def bug_strikes_back(bug, party, camera):
    t = BUG_HITS
    m = bug.move
    m.to(9.05, 9.6, back, x=-40, r=-3, sy=1.05, sx=.98)                     # rears up
    m.wobble(9.5, 9.86, 'x', 2.4, 17, fade=False)
    m.to(9.86, t, ease_in, arc=46, x=178, r=2, sx=1.08, sy=.95)             # leaps at them
    m.to(t + .1, t + .3, ease_out, x=186, sx=1, sy=1)
    m.jump(10.62, 11.2, 54, x=0, r=0)
    m.land(11.2, .12)
    bug.pose(9.1, 9.86, 'rear').pose(9.86, 10.66, 'leap')
    bug.ghost(9.9, 10.3, .05, .34).ghost(9.9, 10.3, .1, .16)

    # everyone is pushed back, one after another
    thrown = [(52, 5, 34), (30, 4, 26), (22, 3, 20), (16, 6, 40)]
    for i, (hero, (push, tilt, lift)) in enumerate(zip(party, thrown)):
        at = t + i * .045
        hero.move.to(at, at + .36, ease_out, arc=lift, x=push, r=tilt)
        hero.move.jump(at + .5, at + .86, 16, x=0, r=0)
        hero.move.land(at + .86, .09, .3)
        hero.pose(at, at + .6, 'hurt')
    shake(camera, t, 11, .5)


def codex_reviews(codex, bug, camera):
    m = codex.move
    m.to(13.6, 14.0, back, x=16, r=3)
    m.to(14.08, 14.28, ease_in, arc=12, x=-52, r=0)
    m.to(14.28, 14.46, ease_out, x=-72, sx=1.05, sy=.97)
    m.to(14.46, 14.8, sx=1, sy=1)
    m.to(15.02, 15.3, x=-84)
    m.jump(15.86, 16.3, 44, x=0)
    m.land(16.3, .1)
    codex.pose(13.55, 14.1, 'swing').pose(14.1, 14.28, 'step').pose(14.28, 15.06, 'look').pose(15.06, 15.9, 'hop')

    a, b = FIRST_FINDING, SECOND_FINDING
    bug.move.hit(a, .1, 6).to(a + .08, a + .3, snap, x=-22, r=-3)
    bug.move.hit(b, .1, 6).to(b + .08, b + .3, snap, x=-40, r=-5).to(b + .45, b + .95, x=0, r=0)
    bug.pose(a, b + .6, 'hurt').flash(a, b)
    shake(camera, a, 4, .25)
    shake(camera, b, 5, .25)


def grok_scans(grok):
    t = GROK_LANDS
    m = grok.move
    m.to(18.0, 18.24, ease_out, sx=1.1, sy=.88)                             # crouch
    m.wobble(18.24, 18.48, 'x', 1.4, 20, fade=False)
    m.to(18.48, 18.76, ease_out, y=-150, x=-16, sx=.93, sy=1.1)             # up
    m.to(18.76, 19.1, ease_out, y=-176, x=-22, sx=1, sy=1)                  # hang in the air
    m.to(19.1, 19.42, y=-168)
    m.to(19.42, t, ease_in, y=0, x=-22, sx=.95, sy=1.07)                    # and down
    m.land(t, .26, .5)
    m.jump(20.32, 20.66, 22, x=0)
    grok.pose(18.0, 18.48, 'crouch').pose(18.48, 18.78, 'leap').pose(18.78, 19.6, 'scout').pose(19.6, 20.3, 'touchdown')
    grok.ghost(18.48, 18.78, .04, .34).ghost(19.5, 19.76, .04, .3)


def joestar_ships_it(joestar, bug, camera):
    t = FINAL_HIT
    m = joestar.move
    m.to(22.5, 22.82, ease_out, x=26, sx=1.07, sy=.93)                      # charge
    m.wobble(22.82, 23.18, 'x', 1.8, 19, fade=False)
    m.to(23.18, 23.44, ease_out, y=-150, x=-62, r=-7, sx=.93, sy=1.09)      # leap
    m.to(23.44, 23.74, y=-196, x=-126, r=3, sx=1, sy=1)                     # hang
    m.to(23.74, t, ease_in, y=-84, x=-206, r=-13, sx=1.03, sy=1.05)         # cut
    m.wobble(t, t + .16, 'y', 3, 26, fade=False)                            # hit-stop
    m.to(t + .16, t + .3, ease_in, y=0, x=-160, r=0, sx=1, sy=1)
    m.land(t + .3, .2, .5)
    m.jump(25.12, 25.72, 130, x=0)
    m.land(25.72, .16)
    joestar.pose(22.5, 23.18, 'charge').pose(23.18, 23.46, 'leap').pose(23.46, 23.76, 'hang').pose(23.76, t + .2, 'cut')
    joestar.pose(t + .2, 24.9, 'kneel').pose(24.9, 25.72, 'hop').pose(25.72, 25.95, 'charge')
    for lag, opacity in ((.035, .42), (.07, .26), (.105, .13)):
        joestar.ghost(23.2, t + .1, lag, opacity)

    m = bug.move
    m.hit(t, .17, 11, 26)
    m.to(t + .16, t + .5, snap, arc=26, x=-74, r=-9).to(t + .62, t + 1.05, x=-22, r=0)
    m.land(t + 1.05, .08, .3)
    m.wobble(25.05, 26.4, 'r', 2.6, 1.5, fade=False)                        # dizzy
    m.wobble(25.05, 26.4, 'x', 7, .75, fade=False)
    m.to(26.4, 26.56, ease_in, sy=1.04)                                     # and over
    m.land(26.56, .16, .5)
    bug.pose(t, t + 1.02, 'hurt').pose(t + 1.02, 26.52, 'dizzy').pose(26.52, 27.95, 'fainted').flash(t)
    shake(camera, t, 17, .7)
    shake(camera, 26.56, 6, .35)
    camera.to(22.6, 23.5, sx=1.13, sy=1.13, x=30, y=12)
    camera.to(t + .02, t + .14, ease_out, sx=1.17, sy=1.17)
    camera.to(24.5, 25.3, sx=1, sy=1, x=0, y=0)


def bug_leaves(bug, camera):
    """Sucked out through the hole. It tumbles around its middle, so the feet are placed by hand."""
    m = bug.move
    m.wobble(27.45, 27.95, 'x', 5, 14, fade=False)
    m.to(27.5, 27.95, ease_in, x=-16, r=5)
    x, y = FEET['bug']
    half, frames = 150, 24
    for i in range(1, frames + 1):
        k = ease_in(i / frames)
        size, turn = lerp(1, .05, k), -460 * k
        middle_x = lerp(205, HOLE[0], k)
        middle_y = lerp(312, HOLE[1], k) - 60 * math.sin(math.pi * k)
        m.to(27.95 + (i - 1) * .7 / frames, 27.95 + i * .7 / frames, linear, sx=size, sy=size, r=turn,
             x=middle_x - half * size * math.sin(math.radians(turn)) - x,
             y=middle_y + half * size * math.cos(math.radians(turn)) - y)
    m.to(28.63, 28.65, linear, o=0)
    bug.pose(27.95, 28.7, 'hurt')
    shake(camera, 28.0, 5, .5)


def party_cheers(party):
    for i, (hero, height) in enumerate(zip(party, (30, 44, 36, 58))):
        start = 27.25 + i * .11
        for hop in range(4):
            t = start + hop * .78
            m = hero.move
            m.to(t, t + .07, ease_out, sx=1.08, sy=.9)
            m.to(t + .07, t + .17, ease_out, sx=.96, sy=1.06)
            m.to(t + .1, t + .56, linear, arc=height)
            m.to(t + .56, t + .63, ease_out, sx=1.1, sy=.88)
            m.to(t + .63, t + .78, ease_out, sx=1, sy=1)
        hero.pose(start, start + 3.12, 'cheer')


def play(cast):
    """Fill in everybody's timeline. Returns the camera, which is only one more Move."""
    camera = Move()
    joestar, claude, codex, grok, bug = (cast[n] for n in ('joestar', 'claude', 'codex', 'grok', 'bug'))
    party = (joestar, claude, codex, grok)
    bug_comes_in(bug, camera)
    claude_writes(claude, bug, camera)
    bug_strikes_back(bug, party, camera)
    codex_reviews(codex, bug, camera)
    grok_scans(grok)
    joestar_ships_it(joestar, bug, camera)
    bug_leaves(bug, camera)
    party_cheers(party)
    return camera
