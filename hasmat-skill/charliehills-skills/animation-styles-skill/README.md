# 12 Claude Animation Styles

Animate anything in knitted wool, clay, toy bricks, marble and 8 more handmade styles. Every frame is code. No AI images, no AI video.

<p align="center"><img src="assets/12-claude-animation-styles.gif" width="540" alt="One cat animated in 12 styles, each one coming apart and being rebuilt from its own material"></p>

Your subject acts for 2 seconds, comes apart, then gets rebuilt out of its own material. Wool knits itself row by row. Bricks drop in from the floor up. Marble breaks into blocks.

It works on more than cats. Here's the same skill with a penguin:

![A penguin in clay, knitted wool and toy bricks, beside the clay cat](assets/penguin.png)

## Install

You need [Claude Code](https://claude.com/claude-code), [Blender](https://www.blender.org/download/), [Node.js](https://nodejs.org) 22+ and [FFmpeg](https://ffmpeg.org/download.html). The last three are free.

```bash
claude plugin marketplace add charlie947/animation-styles-skill
claude plugin install animation-styles-skill@animation-styles-skill
```

Or copy it in by hand:

```bash
git clone https://github.com/charlie947/animation-styles-skill
cp -R animation-styles-skill/skills/animation-styles ~/.claude/skills/
cd ~/.claude/skills/animation-styles && npm install
```

## Try it

Start a new session and paste:

```
/animation-styles Animate a sleepy fox in knitted wool. Make it a 4-second loop.
```

Claude makes test frames, picks the 3 weakest things, fixes them, then renders the full loop.

## The 12 styles

| Built in Blender | Drawn in the browser |
|---|---|
| Knitted wool, foil balloon, clay, toy bricks, marble, origami, chocolate | Stained glass, chalk, embroidery, oil paint, paper pop-up |

To see the cat in any style, run this in the skill folder:

```bash
node styles/make-style.js toy-bricks cat.gif
```

Add a size for upright video: `node styles/make-style.js clay cat.mp4 1080 1920`.

## The full guide

A ready-to-paste prompt for all 12 styles, plus fixes for common problems: [charliehills.ai/guides/12-claude-animation-styles](https://charliehills.ai/guides/12-claude-animation-styles)
