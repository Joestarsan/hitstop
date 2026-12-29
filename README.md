# hitstop

**My [GitHub profile](https://github.com/Joestarsan) has a boss fight in it. This is the engine.**

<img src="examples/boss_fight/fight.svg" width="100%" alt="An RPG boss fight on a spaceship. Joestar and three robots, Claude, Codex and Grok, take turns hitting a giant bug until it flies out into space.">

That is one SVG file. No JavaScript, no GIF, no video. GitHub will not run a script inside a README, but it does play CSS. So the jumps, hits and explosions are worked out in Python first and written into the picture as keyframes.

## Why it feels like a hit

Both knights below leave at the same moment, connect at the same moment and walk home at the same moment.

<img src="examples/compare.svg" width="100%" alt="The same attack twice. On the left a red knight slides into a slime. On the right the knight winds up, leaps, freezes on contact, and the slime flies back in a shower of sparks.">

The left one is not wrong. It is just easing. The right one does what fighting games do:

1. **Wind up.** Lean back before going forward, so the eye knows something is coming.
2. **Leave ghosts.** Two faded copies follow a few hundredths of a second behind.
3. **Stop.** On contact both of them tremble on the spot for 0.13 seconds while the flash, the sparks and the number go off around them. That pause is called hit-stop, and it is where the weight comes from.
4. **Then let go.** Only now the slime flies, and it covers most of the way in the first few frames.
5. **Land.** Squash, wobble, settle, dust.

The whole thing is in [examples/compare.py](examples/compare.py).

## Try it

```bash
git clone https://github.com/Joestarsan/hitstop
cd hitstop
python3 -m examples.jump
```

Open `examples/jump.svg` in a browser. This one needs Python 3.9 and nothing else. The other two draw text, so they want one package:

```bash
pip install "fonttools[woff]"
python3 -m examples.compare
python3 -m examples.boss_fight
```

## Make something move

```python
from hitstop import Actor, Loop, back, ease_out, save, svg

loop = Loop(3)  # seconds, then it starts over
box = Actor(loop, 'box', 200, 210, {
    'idle': '<rect x="-35" y="-70" width="70" height="70" rx="10" fill="#ff3b2a"/>',
})

box.move.to(.4, .8, back, sx=1.15, sy=.8)           # wind up
box.move.to(.9, 1.0, ease_out, sx=.88, sy=1.14)     # stretch
box.move.jump(.9, 1.5, 120, x=200)                  # fly
box.move.land(1.5, .3)                              # squash, wobble, settle
box.move.to(2.2, 2.7, x=0)                          # walk back

save('jump.svg', svg(600, 260, 'A box jumps', [loop], box.draw(), box.defs()))
```

You only say where things go and when. Every step starts from wherever the last one stopped.

| You write | You get |
|---|---|
| `move.to(start, end, ease, x=.., r=.., sy=..)` | go to a pose |
| `move.jump(start, end, height, x=..)` | an arc |
| `move.land(t)` | squash and wobble |
| `move.hit(t)` | the hit-stop |
| `actor.pose(start, end, 'leap')` | another drawing for a while |
| `actor.ghost(start, end, lag, opacity)` | a trail |
| `actor.flash(t)` | a white blink |
| `slash` `thrust` `burst` `ring` `dust` `gather` `number` | the effects |

A camera is just one more `Move` around the whole scene.

Then put the file into your repo and show it like any picture:

```html
<img src="fight.svg" width="100%" alt="say what happens in it">
```

## Your own characters

A pose can be a few SVG shapes, like the knight above, or a drawing. My crew was drawn by an image model, one sheet of poses per character. This is the part of the prompt that made it work:

> The SAME character in every cell, identical design, proportions and line weight, drawn at the SAME scale. Transparent background, wide empty gaps, nothing touches, full body always visible, no shadows, no motion lines, no text. Exaggerate the poses like key frames of a fighting game: clear silhouettes, strong line of action. 1) deep crouch before a jump 2) taking off, body stretched long and diagonal 3) ...

Then cut the sheet (`pip install pillow`):

```python
from PIL import Image
from hitstop.pictures import cut_sheet, picture

names = ['idle', 'crouch', 'leap', 'hurt']
drawings = cut_sheet(Image.open('hero.png'), columns=2, rows=2)
hero = Actor(loop, 'hero', 300, 400, {n: picture(d, scale=.5) for n, d in zip(names, drawings)})
```

It follows outlines, not a grid, so a sword may reach into the next cell. If your model cannot do transparency, ask for a flat `#FF00FF` background and run `key_out` first. The space outside the ship's windows is made that way.

## How it works

Every move is sampled 40 times a second. Then every sample that a straight line already hits within 0.35 pixels is thrown away. In the boss fight that leaves 2134 poses out of 4538. What is left becomes one `@keyframes` block per moving thing, all on the same 32 second clock.

GitHub shows a README picture under strict rules, and `save` refuses to write a file that breaks them:

| In the picture | On GitHub |
|---|---|
| scripts, event handlers | never run |
| fonts, pictures, styles from other files | never load, so text becomes outlines and pictures are embedded |
| CSS keyframes, transforms, filters | work |
| people who turned motion off | get a still picture |

## Good to know

- The fight is 1.9 MB, most of it drawings. The shapes-only comparison is 87 KB.
- On my Mac this page runs at 120 frames a second in Chrome and 60 in Safari's engine. I have not measured Firefox or old phones.
- Two animated files on one page do not stay in sync, each starts when it loads.
- `python3 -m unittest` rebuilds every example and fails if a single byte differs from the file in the repo.

## Credits

I directed, Claude wrote most of the code, and my main contribution was saying "juicier" until it was.

The code is [MIT](LICENSE). The drawings in [examples/boss_fight/art](examples/boss_fight/art) are my crew and are not part of that: look, learn, and bring your own fighters. The fonts are Press Start 2P and Bangers, under the [Open Font License](examples/fonts/OFL.txt). The names Claude, Codex and Grok belong to Anthropic, OpenAI and xAI. They are not involved in this repo, the robots are only how I picture my crew.

[@Joestar_sann](https://x.com/Joestar_sann)
