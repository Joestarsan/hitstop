"""Short, quiet alternatives to the battle for profile and project READMEs."""
import random
import re
from . import Loop, svg
from .dojo import WHITE, THEMES, path
from .profile import lettering, LABEL

# Center x, top y, maximum width and pixel size. Shared with the web editor.
LAYOUTS = {
    'fight': [[244, 18, 420, 5], [836, 18, 420, 5]] + [[540, 459, 820, 6]] * 3,
    'skyline': [[404, 109, 716, 10], [404, 213, 716, 4]],
    'terminal': [[531, 114, 866, 7], [531, 226, 866, 5]],
}


def skyline(loop, colors):
    base, sky, mid, far, light, coral = colors
    defs = (f'<linearGradient id="dusk" x2="0" y2="1"><stop stop-color="#0b112b"/>'
            f'<stop offset=".55" stop-color="{sky}"/><stop offset=".87" stop-color="{base}"/>'
            f'<stop offset="1" stop-color="{mid}"/></linearGradient>')
    body = '<rect width="1080" height="410" fill="url(#dusk)"/>'
    rng = random.Random(53)
    pulse = loop.track([(0, 'opacity:.2'), (2, 'opacity:1'), (4, 'opacity:.2'),
                        (6, 'opacity:1'), (8, 'opacity:.2')], 'ease-in-out')
    stars = ''.join(f'<circle cx="{rng.randrange(1080)}" cy="{rng.choice((rng.randrange(96),rng.randrange(245,270)))}" r="{rng.choice((1,1,1,2))}"/>'
                    for _ in range(74))
    body += f'<g class="{pulse}" fill="{WHITE}">{stars}</g>'
    for i in (134, 111, 99, 82):
        opacity = 1 if i == 82 else .08
        body += f'<circle cx="905" cy="152" r="{i}" fill="{WHITE}" opacity="{opacity}"/>'
    for i in range(7):
        body += path(f'{rng.randrange(770,975)} {rng.randrange(146,212)}h144l-39 {rng.randrange(1,5)}h-188', mid)
    streak = loop.track([(0, 'opacity:0;transform:translate(0,0)'), (1, 'opacity:0;transform:translate(0,0)'),
                         (1.3, 'opacity:1;transform:translate(-174px,42px)'),
                         (1.59, 'opacity:0;transform:translate(-348px,84px)')])
    body += f'<g class="{streak}" opacity="0">' + path('789 13L550 77 551 72', WHITE) + '</g>'
    for layer, color in enumerate((far, '#211d40', '#101027')):
        x = -8
        while x < 1080:
            w = rng.randint(22, 57)
            top = rng.randrange(261, 324) + 27*layer
            if x > 766:
                top -= rng.randrange(15, 97)
            body += path(f'{x} {top}h{w}V410H{x}', color)
            if rng.randrange(3) == 0:
                body += path(f'{x+5} {top}v-10h4v-14h2v14h7v11', color)
            if layer:
                lights = ''
                for y in range(top+9, 394, 11):
                    for p in range(x+5, x+w-4, 9):
                        if rng.randrange(6) == 0:
                            lights += f'M{p} {y}h4v5h-4Z'
                body += f'<path fill="{rng.choice((light, base, WHITE))}" opacity=".72" d="{lights}"/>'
            x += w
    # A lattice tower with a slowly blinking beacon, and a commuter train on the viaduct.
    body += (path('886 368L936 206 939 126 943 126 948 206 998 368 981 368 942 237 904 368', '#101027')
             + path('916 201H965V215H916M902 252H979V261H902M923 167H958V177H923', '#101027')
             + path('918 204H963V209H918M904 253H977V255H904M926 169H955V172H926', coral)
             + f'<circle class="{pulse}" cx="941" cy="124" r="4" fill="{coral}"/>')
    train = loop.track([(0, 'transform:translateX(-610px)'), (8, 'transform:translateX(1120px)')])
    cars = ''
    for x in range(0, 600, 120):
        cars += path(f'{x} 344h103l13 16v8H{x}', '#242446', '#090c22', 2)
        cars += path(f'{x+1} 361h112v3H{x+1}', light)
        for i in range(6):
            cars += path(f'{x+6+i*17} 349h12v8h-12', WHITE)
    body += f'<g class="{train}">{cars}</g>' + path('0 369H1080V379H0', '#080b1f')
    for x in range(15, 1080, 108):
        body += path(f'{x} 377h70l-25 12v21h-20v-21', '#080b1f')
    return defs, body


def terminal(loop, colors):
    light = colors[4]
    body = path('0 0H1080V410H0', '#0d121b') + path('0 0H1080V66H0', '#1a2330')
    for i, fill in enumerate(('#ff7779', '#ffd169', '#5de7ab')):
        body += f'<circle cx="{39+30*i}" cy="33" r="8" fill="{fill}"/>'
    body += lettering('./PROFILE', 536, 23, 320, 3, '#adc4d4')
    body += path('47 122L75 141 47 160V149L60 141 47 132', light)
    body += path('52 225H59V234H68V241H59V250H52V241H43V234H52', light)
    body += path('38 310H1042V312H38', '#293744')
    body += lettering('READY', 91, 350, 126, 3, light)
    cursor = loop.track([(t/2, f'opacity:{1-t%2}') for t in range(17)], 'steps(1,end)')
    body += f'<path class="{cursor}" d="M150 348h13v25h-13Z" fill="{light}"/>'
    for i, x in enumerate(range(842, 1040, 13)):
        track = loop.track([(j, f'transform:scaleY({.3 + ((i*5+j*7)%11)/12:.2f})')
                            for j in range(8)] +
                           [(8, f'transform:scaleY({.3 + ((i*5)%11)/12:.2f})')],
                           'ease-in-out', f'transform-origin:{x}px 361px')
        body += f'<rect class="{track}" x="{x}" y="341" width="7" height="40" rx="3" fill="{light}"/>'
    return '', body


def cover(name, line, style='skyline', theme='violet', *, template=False):
    if not re.fullmatch(r'[A-Za-z0-9 ._!+#/-]{1,39}', name) or not name.strip() or not LABEL.fullmatch(line) or not line.strip():
        raise ValueError('use A-Z, 0-9, spaces or . _ ! + # / - for the name (1-39) and line (1-32)')
    loop = Loop(8)
    colors = THEMES[theme]
    defs, body = {'skyline': skyline, 'terminal': terminal}[style](loop, colors)
    for i, value in enumerate((name, line)):
        x, y, width, size = LAYOUTS[style][i]
        text = f'__NAME{i}__' if template else lettering(value, x, y, width, size, WHITE)
        cls = loop.track([(0, 'opacity:0;transform:translateY(9px)'),
                          (.6+i*.28, 'opacity:1;transform:translateY(0)'),
                          (7.45, 'opacity:1;transform:translateY(0)'),
                          (8, 'opacity:0;transform:translateY(9px)')], 'ease-out')
        body += f'<g class="{cls}">{text}</g>'
    return svg(1080, 410, '__TITLE__' if template else f'{name} | {line}', [loop], body, defs)
