"""Original scenery and character poses for the profile fight. All coordinates local."""
import random

INK, PLUM, WHITE, SUN = '#110e25', '#35203e', '#fff5d2', '#ffcb61'
# Horizon, twilight, distant ridge, near ridge, blade and scarf
THEMES = {
    'ember': ('#ff9559', '#572251', '#bd4554', '#702a50', '#64fcf6', '#ff3047'),
    'jade': ('#72efd0', '#0d234c', '#298a95', '#16526b', '#fff598', '#ff5062'),
    'violet': ('#ff8ebd', '#281650', '#9b459c', '#572d80', '#6bffed', '#f73577'),
}


def path(d, fill=INK, edge=None, width=3):
    stroke = f' stroke="{edge}" stroke-width="{width}" stroke-linejoin="round"' if edge else ''
    return f'<path d="M{d}Z" fill="{fill}"{stroke}/>'


def group(art, transform):
    return f'<g transform="{transform}">{art}</g>'


def fox(blade, scarf, striking=False):
    """The runner's weight shifts to the front leg on contact."""
    coat, blue = '#343d75', '#809ada'
    legs = (path('-16 -68L14 -58 -27 -36 -66 -3 -92 -3 -84 -14 -71 -18 -43 -58', INK)
            + path('-13 -58L12 -70 52 -46 53 -12 66 -3 63 0 33 0 27 -34 -13 -30', coat, INK, 5)
            + path('36 -41L54 -49 52 -13 65 -3 32 -3', INK)
            + path('34 -39L52 -45 52 -40 35 -34M-73 -21L-60 -37 -49 -28 -55 -24', blue))
    body = (
        path('-16 -96L12 -101 33 -60 10 -50 -29 -26 -21 -45 -69 -29 -34 -78', coat, INK, 5)
        + path('-18 -90L-34 -53 -62 -35 -28 -75M6 -96L26 -64 16 -61', blue)
        + path('-26 -67L25 -76 29 -66 -28 -56', INK)
        + path('-23 -65L22 -73 19 -68 -24 -61', SUN)
        + path('-11 -105Q-49 -142 -81 -134T-144 -158L-121 -127 -142 -134Q-110 -104 -75 -113T-21 -86',
               scarf, INK, 3)
        + path('-18 -104Q-72 -119 -101 -97T-174 -97Q-135 -64 -95 -85T-12 -90', scarf)
        + path('-27 -103Q-72 -124 -94 -120L-115 -126Q-69 -127 -27 -103', '#ff9981')
        + path('-21 -110L-37 -112 -23 -121 -32 -127 -14 -132 -22 -146 -3 -142 14 -158 14 -142 35 -147 30 -128 23 -99', INK)
        + path('-9 -116L-14 -149 7 -134 24 -137 41 -153 37 -121 47 -115 27 -97 2 -101', WHITE, INK, 4)
        + path('-8 -140L2 -130 -5 -130M36 -143L34 -130 29 -132M20 -125L14 -132 19 -132 24 -129', scarf)
        + path('-5 -126L18 -115 14 -111 5 -112M28 -117L37 -127 35 -117 30 -114M39 -113L43 -114 35 -109')
        + path('-5 -117L6 -108 16 -107 11 -102M27 -111L30 -104 24 -102', scarf)
        + path('-22 -109Q8 -96 32 -102L25 -89 -4 -82 -25 -93', scarf, INK)
        + path('-20 -105L5 -98 20 -98 6 -94', '#ff9c76')
    )
    if striking:
        arm = path('-6 -86L54 -88 73 -100 85 -89 61 -72 -2 -65', coat, INK, 5)
        hand = 'translate(76 -90) rotate(10)'
    else:
        arm = path('-10 -83L-20 -60 20 -51 35 -70 25 -80 12 -70 4 -85', coat, INK, 5)
        hand = 'translate(29 -71) rotate(-23)'
    sword = (path('-33 -6H15V6H-33', INK)
             + path('12 -5L128 -7 152 -13 133 0 12 5', WHITE, INK, 3)
             + path('16 0L128 -5 150 -11 132 0 16 5', blade)
             + path('7 -18H14V16H7', SUN, INK)
             + path('-12 -9L1 -10 4 7 -10 11', blue, INK))
    return legs + group(body + arm + group(sword, hand), 'translate(30 0) skewX(-12)' if striking else 'translate(0 0)')


def oni():
    red, coral, gold = '#a62042', '#fa4b44', '#f99f43'
    legs = ''
    for direction in (1, -1):
        leg = (path('6 -90L54 -105 89 -70 83 -27 105 -9 102 0 46 0 32 -38 4 -50', INK, INK, 6)
               + path('36 -61L85 -76 80 -29 51 -21', red, INK)
               + path('43 -49L80 -59 80 -54 45 -43M48 -35L77 -45 78 -42 51 -30', gold))
        legs += group(leg, f'scale({direction} 1)')
    armor = (
        path('-71 -167L-17 -200 45 -198 99 -173 124 -104 92 -106 115 -55 63 -66 44 -81 -50 -85', PLUM, INK, 7)
        + path('0 -170L62 -191 89 -153 45 -94 -12 -105', red, INK, 5)
        + path('-74 -120L61 -119 70 -96 95 -59 27 -68 -9 -53 -93 -67', red, INK, 6)
        + path('-61 -107L60 -102 65 -95 -65 -98M-69 -90L76 -89 80 -82 -75 -83M-83 -75L-15 -71 -14 -65', INK)
        + path('-69 -135L35 -132 55 -115 0 -101 -74 -118', INK)
        + path('-34 -129L-9 -118 -32 -105 -53 -118', gold)
        + path('-74 -173L-118 -155 -126 -110 -105 -88 -72 -100 -40 -144', red, INK, 6)
        + path('-132 -142L-140 -113 -118 -91 -95 -106 -97 -143 -109 -155', PLUM, INK, 5)
        + path('-131 -141L-110 -145 -125 -135M-137 -123L-120 -107 -108 -116 -120 -113', coral)
    )
    head = (
        path('-74 -184Q-70 -224 -17 -229L15 -220 36 -178 52 -151 -77 -158', red, INK, 6)
        + path('-60 -207L-79 -229 -101 -269 -98 -224 -73 -193 -49 -190', gold, INK, 4)
        + path('-78 -192L4 -194 -5 -140 -36 -124 -69 -133 -71 -153 -88 -165', INK, INK, 5)
        + path('-76 -181L-45 -164 -72 -168M-38 -166L1 -186 -12 -166', '#ff372a')
        + path('-69 -177L-51 -168 -65 -171M-30 -171L-3 -181 -13 -173', WHITE)
        + path('-69 -153L-40 -155 -4 -163 -13 -138 -39 -129 -63 -135', red)
        + path('-60 -147L-20 -150 -33 -139 -56 -140')
        + path('-61 -140L-74 -163 -51 -143M-29 -143L-6 -168 -17 -140', WHITE)
        + path('-92 -190L-56 -205 10 -201 31 -184 -42 -190', coral, INK, 5)
        + path('-47 -207L-13 -214 12 -237 25 -275 34 -238 18 -207 -23 -185', SUN, INK, 5)
        + path('-14 -209L14 -229 25 -258 19 -222', WHITE)
        + path('-65 -223L-46 -238 -45 -219 -59 -209', SUN, INK))
    fist = (
        path('9 -166L52 -209 126 -191 110 -177 139 -154 120 -152 142 -127 43 -128', red, INK, 6)
        + path('28 -177L57 -198 115 -189 86 -185 63 -188', coral)
        + path('24 -165L119 -173 123 -167 39 -158M43 -149L125 -150 128 -144 53 -142', INK)
        + path('47 -128L125 -133 140 -94 97 -55 67 -66 40 -86', PLUM, INK, 7)
        + path('48 -130L96 -133 116 -112 68 -98 42 -106', red, INK)
        + path('51 -124L91 -128 58 -116M79 -70L75 -91 83 -93M99 -75L98 -96 106 -99', gold))
    return legs + armor + head + fist


def valley(loop, colors):
    horizon, sky, far, near, _, _ = colors
    defs = (f'<linearGradient id="sky" x2="0" y2="1"><stop stop-color="{INK}"/>'
            f'<stop offset=".29" stop-color="{sky}"/><stop offset=".76" stop-color="{horizon}"/>'
            f'<stop offset="1" stop-color="{SUN}"/></linearGradient>'
            f'<linearGradient id="sun" x2="0" y2="1"><stop stop-color="{WHITE}"/>'
            f'<stop offset=".68" stop-color="{SUN}"/><stop offset="1" stop-color="{horizon}"/></linearGradient>')
    scene = ('<rect width="1080" height="452" fill="url(#sky)"/>'
             '<circle cx="530" cy="270" r="163" fill="#ffdf8e" opacity=".09"/>'
             '<circle cx="530" cy="270" r="148" fill="#ffdf8e" opacity=".13"/>'
             '<circle cx="530" cy="270" r="133" fill="url(#sun)"/>')
    rng = random.Random(8)
    for i in range(29):
        x, y = rng.randrange(1080), rng.randrange(85, 280)
        scene += f'<path d="M{x} {y}h{rng.randrange(22,185)}l-26 {rng.randrange(1,6)}H{x-45}Z" fill="{horizon}" opacity=".48"/>'
    for i in range(7):
        y = 249 + 14 * i
        scene += path(f'397 {y}h266l-5 {i+1}H407', horizon)
    scene += (path('0 208L87 229 165 168 284 267 336 235 446 319 488 291 549 324 706 198 761 242 847 176 947 258 1080 189V420H0', far)
              + path('0 246L117 254 236 337 354 291 462 348 578 371 730 304 785 329 938 246 1080 294V430H0', near))
    temple = path('-18 0V-84H18V0M-2 -87V-119L2 -119V-87', near)
    for tier in range(3):
        temple += group(path('-42 0Q-14 -3 0 -19Q14 -3 42 0L33 6H-33', near),
                        f'translate(0 {-80+tier*23}) scale({.7+tier*.17:.2f} 1)')
    scene += group(temple, 'translate(360 318)') + group(temple, 'translate(702 330) scale(.65)')
    for x in (64, 1020):
        scene += group(path('-13 0L-7 -279 8 -279 19 0M-100 -292Q-15 -251 105 -276L87 -259Q0 -236 -100 -265M-95 -243L89 -234 84 -225 -94 -233'), f'translate({x} 420)')
    scene += path('0 306L129 354 258 376 449 390 627 384 857 359 1080 299V520H0')
    scene += path('0 394H1080V438H0', PLUM) + path('0 394H1080V399H0', horizon)
    for x in range(0, 1160, 109):
        scene += path(f'{x} 398l{(x-540)//12} 41h10L{x+3} 398')
    scene += path('0 420H1080V437H0') + path('0 436H1080V438H0', near)
    drift = loop.track([(0, 'transform:translate(0,0)'), (loop.seconds, 'transform:translate(-540px,105px)')])
    petals = ''
    for i in range(36):
        x, y = rng.randrange(1620), rng.randrange(50, 320)
        petals += path(f'{x} {y}q-6 10 -15 4q6 -6 15 -4', WHITE if i % 4 == 0 else horizon)
    return defs, scene + f'<g class="{drift}" opacity=".7">{petals}</g>'
