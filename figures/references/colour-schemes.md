# Colour schemes

Each scheme is a `colours/<name>.colour` file loaded **after** the journal
style. It defines:

- discrete series line styles `ls 1`–`ls 5` (extended `ls 6`–`ls 8`), each a
  distinct colour **and** point shape (● ▲ ■ ▼ ◆) for greyscale safety;
- a continuous `pm3d` palette (`set palette defined …`) for surfaces/maps;
- shared auxiliary styles `ls 100` (dashed grey guide) and `ls 101`
  (solid black fit).

Select with the second `load` line, e.g. `load "viridis.colour"`. Reference
series as `ls N` in plots so the scheme can be swapped without touching the
plot commands.

## Catalogue

| Scheme | Type | Character | Use for |
|--------|------|-----------|---------|
| **bluegold** | Diverging | Navy → gold, **default** | General series plots; two-sided quantities. Legible, print-safe. |
| viridis | Sequential | Purple → yellow, perceptual | Sequential/ordered data; the safe all-rounder. CVD- and greyscale-safe. |
| magma | Sequential | Black → cream, perceptual | Like viridis, warmer; good on white. |
| inferno | Sequential | Black → yellow, perceptual | Like magma with a hotter high end; intensity and temperature maps. |
| plasma | Sequential | Blue → yellow, perceptual | Saturated, no near-black end; bright series on white or dark. |
| cividis | Sequential | Blue → yellow, CVD-optimised | Near-identical for red-green colour-blind readers; safest for accessibility. |
| parula | Sequential | Indigo → yellow, perceptual | MATLAB default look; brighter than viridis. |
| turbo | Rainbow | Blue → red, smooth | MATLAB/Google improved rainbow. Only when a rainbow is required; better than jet. |
| skyrmion | Diverging | Navy → white → deep red | Signed quantities with a zero, e.g. s_z from −1 to +1. Sampled from the fused-skyrmion schematic; pairs with POV-Ray spin renders. |
| RdYlBu | Diverging | Red → blue | Signed data with a meaningful zero (maps especially). |
| purple | Sequential | Cream → purple → black | Single-hue "brand" look. |
| jet | Rainbow | Blue → red | **Discouraged** — not perceptually uniform; only for legacy/compat. |

## Choosing

- **Categorical series** (a few distinct datasets): `bluegold` (default) or
  `viridis` — well-separated, legible colours.
- **Ordered series** (a sweep: fluence, size, field): `bluegold` by default,
  or on request a sequential scheme (`viridis`, `magma`, `inferno`,
  `plasma`, `cividis`, `parula`) so that colour tracks the ordering.
- **Signed / diverging quantity** (positive vs negative, deviation from zero):
  `skyrmion` (blue negative, white zero, red positive), `bluegold` or `RdYlBu`.
- **Continuous surface / heatmap** (`pm3d`): any scheme's palette; prefer a
  perceptual one (`viridis`, `magma`, `inferno`, `plasma`, `cividis`, `parula`). Re-enable the colourbox with
  `set colorbox` (the files `unset colorbox` by default).
- Avoid `jet` for anything quantitative; it invents features that are not in
  the data. If a rainbow is required, use `turbo`.
- For readers with colour vision deficiency, `cividis` and `viridis` are the
  safest choices.

## Light vs dark backgrounds

Series colours are tuned for a **white** background (the print default).

Dark styles (`inverted.journal`, `presentation-dark.journal`) swallow the dark
end of a palette — e.g. `bluegold` `ls 1` (dark navy) and `purple`'s deep
indigos become hard to see on dark grey. **On dark backgrounds prefer a scheme
with mid-to-bright series colours: `viridis`, `plasma`, `parula`, `magma`, or `turbo`.**
Always render and visually check contrast when using a dark style.

## Adding a new scheme

Copy an existing `.colour` file and keep the same structure: header comment,
`set palette defined (...)`, `unset colorbox`, `ls 1`–`ls 8` with `pt`/`ps`/
`lw` matching the house weights (`ps 0.5`, `lw 1.5`), and the shared `ls 100`/
`ls 101` auxiliary block. Choose series colours that are well-separated and
legible on white; sample perceptual maps away from their palest extreme.
