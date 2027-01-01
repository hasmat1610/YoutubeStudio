---
name: animation-styles
description: Animate any subject in one of 12 handmade styles using only code (knitted wool, stained glass, foil balloon, chalk, clay, embroidery, oil paint, toy bricks, paper pop-up, marble, origami, chocolate). Makes a 4-second loop where the subject acts, comes apart and is rebuilt out of its own material. Use when the user types /animation-styles, names one of these styles, or asks for something animated in a material.
---

# /animation-styles

The user gives a subject and a style. You make a 4-second loop as a GIF or an mp4. Everything is code: no AI images, no AI video.

One-time setup: Node.js 22+, FFmpeg, `npm install` in this folder, and Blender (free, blender.org) for the seven 3D styles.

## 1. See the example first
`node styles/make-style.js <style> cat.gif --test` makes 2 frames of the example cat. Drop `--test` for the full loop. Add a width and height for another shape, for example `1080 1920`.

| Drawn in the browser | Built in Blender |
|---|---|
| stained-glass, chalk, embroidery, oil-paint, paper-pop-up | knitted-wool, foil-balloon, clay, toy-bricks, marble, origami, chocolate |

## 2. Swap the subject
Copy `styles/` into the user's project and edit the copy, never the example.
- Browser styles: rewrite `drawCat()` in `cat2d.js`. Keep its shape: every part is one `cut(path, colour, height)` call, so all five styles pick up the new subject.
- Blender styles: replace the parts between `root=empty('root'` and the ground plane in `cat3d.py`. Build from the same helpers (`ball`, `tube`, `ear`), and keep the material names, because the bricks and the wool find parts by name. Then update `pose()` for the new parts. Set `MAIN`, `PALE`, `ACCENT` and `STRIPES` at the top, or the subject keeps the cat's colours.
- `styles/penguin3d.py` is the same file with a penguin swapped in. Compare it with `cat3d.py` to see exactly what changes. Run your own copy with `SCENE=my-subject.py node styles/make-style.js clay out.gif --test`.

## 3. The loop
- 0 to 2.0 seconds: the subject is whole and acting. Frame 1 is always the finished subject.
- 2.0 to 2.55: it comes apart. 2.55 to 4.0: it is rebuilt.
- **The material decides how.** Wool unravels and knits row by row. Bricks drop in from the floor up. Marble breaks into blocks. Chocolate melts to a puddle. Embroidery is sewn by a needle. If the same move would suit another material, pick a better one.

## 4. Check, then fix
Render 2 test frames and look at them. Write down the 3 weakest things, fix them and look again before the full render. Then lay 12 frames out in one picture and check that the subject acts, comes apart and comes back:
`ffmpeg -i out.gif -vf "select='not(mod(n,4))',scale=300:-1,tile=6x2" -fps_mode vfr -frames:v 1 sheet.png`
