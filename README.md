# Ceramic tile print path

A browser prototype for printing a rectangular clay tile with 3D relief on its front, as one continuous path.

Clay extruders cannot stop and restart, so the tile stands upright as a hollow shell with a single bead wall. The nozzle starts once at the back and spirals upward, one lap per layer, with no travel moves. The back and sides are straight. The front wall is pushed outward by the relief pattern.

## What it checks (on the front wall)

- **Leans out too far:** the wall grows outward faster per layer than the chosen maximum angle (default 30 degrees) and will sag.
- **Turn too sharp:** the relief curves tighter than the nozzle width, so the bead cannot follow it.
- **Visible steps:** the wall steps inward by more than about 1.5 nozzle widths between layers.

It also estimates path length, print time, wet clay and the oversize needed for shrinkage (terracotta 7%, stoneware 12%, porcelain 14%, typical values).

## Limits

Open top, single wall, no lid or infill, no G-code export. Time and clay are rough estimates. Shrinkage values are typical, not measured for any specific clay body.

## Build

`python3 build.py` stitches `src/page.tpl.html` and `src/three.min.js` into the single file `index.html`.

## Film

`film/` renders the print simulation as a 30 second video: `python3 film/build.py` builds film.html, `film/render.py <first frame> <last frame> <out.mp4>` renders frames in headless Chrome and pipes them to ffmpeg.
