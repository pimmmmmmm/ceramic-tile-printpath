# Ceramic tile print path

A browser prototype that builds a relief clay tile layer by layer, draws the nozzle path of every layer and checks the tile for things a clay printer struggles with. By Pim Brueren, [pimbrueren.com](https://pimbrueren.com).

Live page: https://pimmmmmmm.github.io/ceramic-tile-printpath/

## What it does

- Five relief patterns (waves, ripples, cells, hex, dunes) with size, crispness, variation, relief height and base thickness.
- Slices the tile into layers and fills each one with concentric nozzle paths, following the outline inwards. Shown in 3D as printed, or as a plan of one layer with a section through the middle. A play button prints it layer by layer.
- Checks, drawn on the tile in colour:
  - **Thinner than the nozzle** (red): relief narrower than the nozzle that sticks up more than two layers.
  - **Slender ridge** (orange): a ridge taller than a set multiple of its width, which wet clay tends to slump.
  - **Visible steps** (blue): shallow slopes where each layer steps further than three nozzle widths. Informational only.
- Readouts for layers, path length, print time, wet clay and printed size.
- Optional shrinkage compensation: terracotta, stoneware or porcelain are printed oversize so they dry and fire to the size you set. The shrink values are typical figures, not measured for any particular clay body.
- Copies the path of the selected layer as SVG in millimetres.

## Limits

This is a first sketch, not a slicer. It does not make G code, does not plan travel moves or seams, leaves small gaps in the middle of very narrow areas, and treats the tile as a height field, so there are no overhangs. Print time and clay weight are rough estimates. The checks use square structuring elements, so they are approximate.

## Build

`index.html` is a single self-contained file. `src/page.tpl.html` is the page and `src/three.min.js` is three.js r147.

```
python3 build.py
```

stitches them into `index.html`.
