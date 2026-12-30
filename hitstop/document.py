"""The finished file, and a check that GitHub will really play it."""
import pathlib
import re
from xml.parsers import expat
from xml.sax.saxutils import escape

STILL = '@media(prefers-reduced-motion:reduce){*{animation:none!important}}'

BROKEN = [
    (r'<script\b', 'a script: GitHub never runs it'),
    (r'\son\w+\s*=', 'an event handler: GitHub never runs it'),
    (r'<foreignObject\b', 'foreignObject: HTML inside a picture is not reliable'),
    (r'@import\b', '@import: a README picture cannot load other files'),
    (r'<text\b', 'live text: the reader may not have the font, draw it with Font'),
    (r'(?:href|src)\s*=\s*["\'](?!#|data:)', 'a link to another file: embed it as data'),
    (r'url\(\s*["\']?(?!#|["\']?#|data:)', 'a link to another file inside the CSS: embed it as data'),
]


def svg(width, height, title, loops, body, defs='', corner=14):
    """Put the scene together. Without motion every element falls back to its plain attributes."""
    css = ''.join(''.join(loop.css) for loop in loops)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img"><title>{escape(title)}</title><style>{css}{STILL}</style><defs>{defs}</defs>'
            f'<clipPath id="all"><rect width="{width}" height="{height}" rx="{corner}"/></clipPath>'
            f'<g clip-path="url(#all)">{body}</g></svg>')


def problems(text):
    """Everything in the file that would not work inside a README."""
    bare = re.sub(r'data:[\w/+.-]+;base64,[A-Za-z0-9+/=]+', 'data:', text)
    found = [why for pattern, why in BROKEN if re.search(pattern, bare)]
    if 'prefers-reduced-motion' not in bare:
        found.append('no still version for people who turn motion off')
    try:
        expat.ParserCreate(namespace_separator=' ').Parse(text, True)
    except expat.ExpatError as error:
        found.append(f'broken XML, the picture will not open: {error}')
    return found


def save(path, text):
    """Write the file, unless GitHub would show it broken."""
    found = problems(text)
    if found:
        raise ValueError(f'{path} would not work on GitHub: ' + '; '.join(found))
    path = pathlib.Path(path)
    path.write_text(text, encoding='utf-8')
    print(f'{path.name}: {len(text) / 1024:.0f} KB')
