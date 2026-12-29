"""Who does what and when. Everything else in this folder follows these numbers."""
import pathlib

from hitstop import Font

WIDTH, HEIGHT, SECONDS = 1200, 640, 32
CREAM, RED, TEAL, GOLD = '#fdecd0', '#ff3b2a', '#3fd0ae', '#ffd166'
INK, PANEL, DEEP = '#03060f', '#070b18', '#050a1a'

FONTS = pathlib.Path(__file__).resolve().parent.parent / 'fonts'
PIXEL = Font(FONTS / 'PressStart2P-Regular.ttf')
COMIC = Font(FONTS / 'Bangers-Regular.woff2')

# the moments something connects
CLAUDE_HITS = 5.6
BUG_HITS = 10.2
FIRST_FINDING, SECOND_FINDING = 14.8, 15.3
GROK_LANDS = 19.72
FINAL_HIT = 23.9

FEET = {'joestar': (586, 458), 'claude': (772, 468), 'codex': (930, 446), 'grok': (1102, 464), 'bug': (221, 462)}
HOLE = (84, 214)  # where the hull is torn open

TURNS = {'CLAUDE': (4.2, 8.7), 'BUG': (8.8, 13.2), 'CODEX': (13.3, 17.7), 'GROK': (17.8, 22.2), 'JOESTAR': (22.3, 26.7)}

LINES = [
    (0, 'a wild BUG got on board!', 'nobody opened the door.'),
    (4.2, 'CLAUDE used WRITE.', "3 lines changed. swears it's done."),
    (8.8, 'BUG used WORKS ON MY SHIP.', 'everyone loses an hour.'),
    (13.3, 'CODEX used REVIEW.', 'found 2 more bugs. in the fix.'),
    (17.8, 'GROK used SCAN.', 'nobody on X is mad yet. morale up.'),
    (22.3, 'JOESTAR used SHIP IT.', "it's super effective!"),
    (26.8, 'BUG left the ship.', 'you got 1 regression test.'),
]
