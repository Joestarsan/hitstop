import re
import unittest

from hitstop import Actor, Loop, Move, ease_in, linear, spring, throw
from hitstop.move import num, thin


class MoveTest(unittest.TestCase):
    def test_a_step_starts_where_the_last_one_stopped(self):
        m = Move().to(0, 1, linear, x=100).to(2, 3, linear, x=200)
        self.assertEqual([m.at(t)['x'] for t in (0, .5, 1, 1.5, 2.5, 9)], [0, 50, 100, 100, 150, 200])

    def test_steps_can_be_written_in_any_order(self):
        a = Move().to(0, 1, x=100).to(2, 3, x=20)
        b = Move().to(2, 3, x=20).to(0, 1, x=100)
        self.assertEqual([a.at(t / 10) for t in range(40)], [b.at(t / 10) for t in range(40)])

    def test_a_jump_peaks_in_the_middle_and_comes_down(self):
        m = Move().jump(1, 2, 80, x=50)
        self.assertAlmostEqual(m.at(1.5)['y'], -80)
        self.assertEqual((m.at(2)['x'], m.at(2)['y']), (50, 0))

    def test_a_landing_squashes_and_recovers(self):
        m = Move().land(1, .2, .5)
        self.assertAlmostEqual(m.at(1.07)['sy'], .8)
        self.assertAlmostEqual(m.at(1.57)['sy'], 1, places=2)

    def test_a_hit_only_shakes_while_it_holds(self):
        m = Move().hit(1, .1, 8)
        self.assertEqual((m.at(.99)['x'], m.at(1.1)['x']), (0, 0))
        self.assertGreater(max(abs(m.at(1 + i / 100)['x']) for i in range(10)), 5)

    def test_a_typo_in_a_pose_is_an_error(self):
        with self.assertRaisesRegex(ValueError, 'scale'):
            Move().to(0, 1, scale=2)

    def test_every_curve_starts_at_0_and_ends_near_1(self):
        for curve in (linear, ease_in, throw, spring):
            self.assertAlmostEqual(curve(0), 0)
            self.assertAlmostEqual(curve(1), 1, places=1)


class ThinTest(unittest.TestCase):
    def test_a_straight_line_needs_two_points(self):
        self.assertEqual(len(thin([(t / 10, [t * 3.0]) for t in range(50)], (.1,))), 2)

    def test_nothing_drifts_further_than_allowed(self):
        m = Move().jump(0, 1, 120, x=300).land(1)
        full = [(t, [m.at(t)['x'], m.at(t)['y']]) for t in m.times()]
        kept = thin(full, (.35, .35))
        self.assertLess(len(kept), len(full))
        for t, values in full:
            after = next(i for i, k in enumerate(kept) if k[0] >= t)
            (t0, a), (t1, b) = kept[max(0, after - 1)], kept[after]
            k = (t - t0) / ((t1 - t0) or 1)
            for v, p, q in zip(values, a, b):
                self.assertLessEqual(abs(v - (p + (q - p) * k)), .3501)


class NumTest(unittest.TestCase):
    def test_short_but_not_wrong(self):
        for value, digits, text in ((12.5, 1, '12.5'), (540, 1, '540'), (540, 0, '540'), (-.04, 1, '0'), (100.0, 2, '100'),
                                    (.125, 2, '0.12'), (-3.10, 1, '-3.1')):
            self.assertEqual(num(value, digits), text)


class LoopTest(unittest.TestCase):
    def test_keyframes_always_cover_the_whole_loop(self):
        loop = Loop(8)
        loop.track([(6, 'opacity:1'), (2, 'opacity:0')])
        self.assertEqual(re.findall(r'([\d.]+)%', loop.css[0]), ['0.000', '25.000', '75.000', '100.000'])

    def test_every_track_gets_its_own_class(self):
        loop = Loop(1, 'z')
        self.assertEqual([loop.track([(0, 'opacity:1')]) for _ in range(3)], ['z1', 'z2', 'z3'])

    def test_windows_cut_hard(self):
        loop = Loop(10)
        loop.windows([(0, 2), (5, 10)])
        self.assertEqual(re.findall(r'([\d.]+)%\{opacity:(\d)\}', loop.css[0]),
                         [('0.000', '1'), ('19.995', '1'), ('20.000', '0'), ('49.995', '0'), ('50.000', '1'), ('100.000', '1')])


class ActorTest(unittest.TestCase):
    def setUp(self):
        self.actor = Actor(Loop(4), 'a', 10, 20, {'idle': '<b/>', 'hit': '<i/>', 'hop': '<u/>'})

    def test_idle_fills_the_gaps(self):
        self.actor.pose(1, 2, 'hit').pose(2, 3, 'hop')
        self.assertEqual(self.actor._idle(self.actor.spans), [(0, 1), (3, 4)])

    def test_two_poses_at_once_is_an_error(self):
        self.actor.pose(1, 2, 'hit').pose(1.5, 3, 'hop')
        with self.assertRaisesRegex(ValueError, "'hop' starts at 1.5"):
            self.actor.draw()

    def test_an_unknown_pose_is_an_error(self):
        with self.assertRaises(KeyError):
            self.actor.pose(0, 1, 'dance')


if __name__ == '__main__':
    unittest.main()
