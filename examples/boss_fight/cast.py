"""The five characters, with every pose they were drawn in."""
import json
import pathlib

from hitstop import Actor, Picture
from hitstop.pictures import embed

from .script import FEET

ART = pathlib.Path(__file__).resolve().parent / 'art'


def load(loop):
    book = json.loads((ART / 'poses.json').read_text())
    cast = {}
    for who, poses in book.items():
        drawings = {name: Picture(embed(ART / who / f'{name}.webp'), **size) for name, size in poses.items()}
        cast[who] = Actor(loop, who, *FEET[who], drawings)
    return cast
