# Figure types

Recipes for the common figure types. For each: what it is, the axis
conventions, the canonical example to copy, and column-mapping guidance.
Copy the example script, then adapt data filenames, columns, labels, limits
and fit.

VAMPIRE output note: output files are whitespace-separated columns with `#`
comment headers. The column order is set by the `output:` keywords in the
VAMPIRE input file — read that input file when present to know which column is
temperature, field, |m|, m_x, etc. When no input file is available, infer from
the data (monotonic ramps are usually the control variable; values in [0,1]
are usually normalised magnetisation) and confirm if ambiguous.

---

## Hysteresis loop — M vs H

Magnetisation versus applied field, forming a loop. Reveals coercive field
(x-intercepts) and remanence (y-intercepts).

- **x:** applied field `{/Symbol m}_0{/:Italic H} (T)` (or Oe/A m⁻¹ as given).
- **y:** normalised magnetisation `{/:Italic M}/{/:Italic M}_{/:Italic s}`,
  usually in [−1, 1].
- **Limits:** symmetric in x with a gap; y a little beyond ±1.
- **Zero axes:** `set xzeroaxis ls 100` and `set yzeroaxis ls 100` — dashed
  guides to read coercivity and remanence.
- **Legend:** usually `top left` (loop fills the centre).
- **Style:** equilibrium loop as a line; dynamic/measured branch as points.
  Connect swept branches so the loop reads as a closed path.
- **Example:** `examples/mvsH/MH.gpl`
  (data columns: `static` → field col 2, m col 3; `8nm` → field col 3, m col 4).

## Magnetisation vs temperature — M(T)

Temperature dependence of magnetisation, dropping to zero at the Curie
temperature T_c.

- **x:** `Temperature (K)`.
- **y:** `{/:Italic M}/{/:Italic M}_{/:Italic s}`, in [0, 1].
- **Fit:** phenomenological Curie–Bloch `m(T) = (1 − T/Tc)^β` for T < Tc,
  else 0 — enforce with a ternary. Restrict the fit range to below T_c.
  Report T_c and β (β ≈ 0.34 for a 3D Heisenberg magnet).
- **Guide:** optional dashed line at m = 0 (`ls 100`), `notitle`.
- **Layering:** fit line first, data points on top.
- **Example:** `examples/mvsT/mvsT.gpl` (data: col 1 = T, col 2 = m).

## Time series — M(t)

Magnetisation (or other observable) versus time; often several curves for a
parameter sweep (laser fluence, applied field, size).

- **x:** `Time (ps)` (or ns/fs) — often shift/scale from raw seconds, e.g.
  `using (($1-t0)*1e12):(...)`.
- **y:** normalised magnetisation, or the observable of interest.
- **Multiple curves:** one `ls` per series in ascending order; put the swept
  quantity + unit in the first legend label, values only thereafter to keep
  the legend compact.
- **Fits/annotations:** exponential or Gaussian (e.g. a laser pulse drawn
  `with filledcurves` in a neutral grey, `notitle`).
- **Example:** `examples/mvstime/mvstime.gpl`
  (data: col 1 = time (s), col 4 = magnetisation; every N to thin dense data).

## 3D surface — raster colour + vector axes

Energy / anisotropy surfaces `E(phi, theta)` and similar `splot`/`pm3d`
surfaces. A vector `pm3d` surface embeds thousands of coloured quads — large,
slow-to-open PDFs. The house technique renders the **colour surface as a raster
image** and composites **crisp vector axes, ticks, labels and wireframe mesh**
on top, giving a small, fast figure with sharp text. It is done entirely inside
gnuplot (no external `pstopdf`/`convert`/`pdftk`):

- **Pass 1** (`pngcairo`): the coloured `pm3d` surface only → `surface.png`.
- **Pass 2** (`pdfcairo`, `multiplot`): the PNG shown as a full-canvas
  background image (`plot … binary filetype=png with rgbimage`), then an
  `splot` of the box + ticks + labels + black mesh on top → the final PDF.

**Alignment** is the crux: both passes use identical `view`, ranges and margins
so the 3D box projects to the same place. Pass 1 draws its annotations in white
(invisible) purely to reserve identical margins; a pinned left margin leaves
room for the y-axis label (gnuplot's 3D auto-margin does not fully protect it).
Keep the PNG aspect ratio equal to the PDF canvas (e.g. 1290:900 = 8.6:6.0 cm).

- **Example:** `examples/anisotropy-surface/3D.gpl` (fully annotated; outputs
  `3D.pdf` plus the reusable `surface.png` raster layer).

Use this pattern for any large filled `pm3d` surface destined for a paper. For a
quick throwaway surface, a direct `pdfcairo` + `set pm3d` splot is fine.

When a request does not match a type above, pick the closest example for the
house scaffolding (style/colour/labels) and adapt the plotting commands.
