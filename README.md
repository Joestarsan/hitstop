# Hitstop · Animated GitHub profile README generator

**Give your AI a GitHub username. Get a profile review, a shortlist of projects worth showing and a new README you can preview before changing anything.** Or make just the animated header in your browser.

[**Open the free editor →**](https://joestarsan.github.io/hitstop/) · [Install the skill](#how-do-i-redesign-my-github-profile-with-ai) · [Try the CLI](#can-i-generate-an-svg-from-the-command-line)

[![Animated GitHub profile example. Joestarsan fights Monday with coffee, one more coffee and out of office.](examples/profile.svg)](https://joestarsan.github.io/hitstop/#v=1&player=Joestarsan)

**Your name. Your final boss.** Try [final exams](https://joestarsan.github.io/hitstop/#v=1&player=atlas&world=violet&boss=FINAL+EXAMS&a=OPEN+BOOK&b=ALL+NIGHT&c=LUCKY+GUESS) or change every move. Zero commits required.

| [Skyline](https://joestarsan.github.io/hitstop/#v=1&style=skyline&world=violet&player=Mika+Chen&line=I+MAKE+TINY+GAMES) | [Terminal](https://joestarsan.github.io/hitstop/#v=1&style=terminal&world=jade&player=atlas.dev&line=BUILDING+TOOLS+FOR+WRITERS) |
| --- | --- |
| ![Mika Chen makes tiny games. A night train crosses a moonlit skyline.](examples/skyline.svg) | ![Atlas builds tools for writers. A minimal terminal with a blinking cursor and equalizer.](examples/terminal.svg) |

I put a [boss fight on my own profile](https://github.com/Joestarsan). Making it required a cast of characters, custom fonts and a pile of Python. Now you can put your name in the scene and download one file. The new artwork is MIT licensed.

## How do I redesign my GitHub profile with AI?

Install the [agent skill](SKILL.md) for Claude Code, Codex or Cursor from the project where you want to use it.

```sh
npx skills add Joestarsan/hitstop
```

Claude Code also supports `/plugin install hitstop --marketplace Joestarsan/hitstop`.

Then ask your agent to try one of these.

> Review my GitHub profile as if you were hiring a game developer. Pick my strongest public projects, explain why and show me a new README with a skyline. Keep my own writing. Preview only.

> I'm learning Python and I have no public repos yet. Give me a simple terminal profile without fake stats.

> Make my GitHub README a boss fight against my backlog. Use my project milestones as the three attacks.

The agent checks public evidence, writes the copy and recommends a style. A local renderer turns [reviewed data](examples/profile.json) into Markdown, a banner and a light, dark and phone-width HTML preview. It refuses to reuse a destination directory. The preview approximates GitHub. Check the final Markdown before publishing.

```sh
python3 make_profile.py examples/profile.json preview
```

Open `preview/preview.html`. Only `README.md` and `profile.svg` belong on your profile. You can run this example offline from a clone. The script does no searching or scoring by itself.

## How do I animate a GitHub README without JavaScript?

1. [Open the editor](https://joestarsan.github.io/hitstop/), choose a style and enter a name or project. For offline use, download [index.html](docs/index.html) with GitHub's **Download raw file** button and open it locally.
2. Download `fight.svg`. Upload it beside your README. For a [GitHub profile](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme), use a public repository named after your username.
3. Click **Copy README** and paste the line into your Markdown. For example,

```md
![Joestarsan vs Monday. Coffee, one more coffee, out of office.](./fight.svg)
```

The editor uses JavaScript locally. The exported SVG runs with CSS alone. No token, hosting service, workflow or API calls needed. People who prefer reduced motion get a still image. Use **Save PNG** for places that strip CSS. **Share remix** copies an editable link containing your labels. Anyone with the link can read them.

## Can I generate an SVG from the command line?

Yes. With Python 3.9+, Node.js and Git available, try this in a new folder.

```sh
npx github:Joestarsan/hitstop yourname --boss "FINAL EXAMS" --theme violet
```

Or use Python alone from a clone. The generator needs no third-party packages.

```sh
git clone https://github.com/Joestarsan/hitstop
cd hitstop
python3 -m hitstop atlas --style skyline --theme violet --line "I MAKE TINY GAMES" -o cover.svg
python3 -m hitstop atlas --style terminal --theme jade --line "BUILDING TOOLS" -o terminal.svg
python3 -m hitstop atlas --boss "FINAL EXAMS" --theme violet --moves "OPEN BOOK" "ALL NIGHT" "LUCKY GUESS"
```

Use `ember`, `jade` or `violet`. Default output is `fight.svg`. To replace an existing file, pass `--force`. The CLI draws uppercase pixel letters, digits and limited punctuation. For other scripts, use the editor. It embeds locally rendered glyphs, so check your device supports the text. Keep labels short for mobile.

<details>
<summary>Can my merged pull requests become moves?</summary>

Yes. Only `--github` makes a network request. It looks up up to three recently updated public merged PRs without a token and prints the Markdown links. Unfilled slots get regular moves. Search can be rate limited. A failed request leaves your previous file alone.

```sh
python3 -m hitstop Joestarsan --github -o recent.svg
python3 -m hitstop Joestarsan --pr crocodilestick/Calibre-Web-Automated#1870 --pr cheaper-inference/OmniRoute#25199 --pr openclaw/openclaw#237446 -o story.svg
```

The second command uses manually supplied labels offline. See [Calibre-Web-Automated](https://github.com/crocodilestick/Calibre-Web-Automated/pull/1870), [OmniRoute](https://github.com/cheaper-inference/OmniRoute/pull/25199) and [OpenClaw](https://github.com/openclaw/openclaw/pull/237446). Long repository names are shortened in the animation.

</details>

## How does the original animation engine work?

The [original spaceship fight](examples/boss_fight/fight.svg) uses the same Python engine. It has separate art permissions. To rebuild the older examples install `fonttools[woff]` and Pillow. To rebuild the standalone editor after changing `editor.html` or the art, run `python3 build_editor.py`. Run `python3 -m unittest` for the Python suite and `node tests/editor.cjs` with jsdom available to compare browser exports and CLI examples.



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

- The original spaceship fight is 1.9 MB, most of it drawings. The shapes-only comparison is 87 KB.
- On my Mac this page runs at 120 frames a second in Chrome and 60 in Safari's engine. I have not measured Firefox or old phones.
- Two animated files on one page do not stay in sync, each starts when it loads.
- `python3 -m unittest` rebuilds every example and fails if a single byte differs from the file in the repo.

## Credits

By Joestar, built with Claude and Codex. The new skyline, terminal, fox, demon and pixel alphabet are included under MIT.

The code is [MIT](LICENSE). The drawings in [examples/boss_fight/art](examples/boss_fight/art) are my crew and are not part of that: look, learn, and bring your own fighters. The fonts are Press Start 2P and Bangers, under the [Open Font License](examples/fonts/OFL.txt). The names Claude, Codex and Grok belong to Anthropic, OpenAI and xAI. They are not involved in this repo, the robots are only how I picture my crew.

[@Joestar_sann](https://x.com/Joestar_sann)

If Hitstop helped you ship a profile you like, a star helps others find it.
