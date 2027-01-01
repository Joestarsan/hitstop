"""Game feel for places where scripts are not allowed.

You describe the motion in Python. hitstop samples it 40 times a second and
writes one SVG file that plays by itself, with plain CSS keyframes inside.
"""
from .actor import Actor, Picture
from .document import problems, save, svg
from .easing import back, clamp, ease_in, ease_in_out, ease_out, lerp, linear, snap, spring, throw
from .effects import burst, dust, gather, number, ring, slash, thrust
from .loop import Loop
from .move import Move
from .text import Font

__version__ = '0.2.0'
__all__ = [
    'Actor', 'Font', 'Loop', 'Move', 'Picture',
    'back', 'clamp', 'ease_in', 'ease_in_out', 'ease_out', 'lerp', 'linear', 'snap', 'spring', 'throw',
    'burst', 'dust', 'gather', 'number', 'ring', 'slash', 'thrust',
    'problems', 'save', 'svg',
]
