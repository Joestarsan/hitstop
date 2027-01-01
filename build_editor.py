"""Compile the portable, offline editor. Run from the repository root."""
import json
from pathlib import Path

from hitstop.covers import LAYOUTS, cover
from hitstop.profile import GLYPHS, THEMES, fight


def build():
    source = Path('editor.html').read_text(encoding='utf8')
    scenes = {'fight': fight('Me', template=True)}
    for style in ('skyline', 'terminal'):
        scenes[style] = cover('Me', 'Hi', style, 'ember', template=True)
    data = dict(scenes=scenes, layouts=LAYOUTS, glyphs=GLYPHS, themes=THEMES)
    return source.replace('/*BUNDLE*/null', json.dumps(data, separators=(',', ':')))


if __name__ == '__main__':
    Path('docs').mkdir(exist_ok=True)
    Path('docs/index.html').write_text(build(), encoding='utf8')
