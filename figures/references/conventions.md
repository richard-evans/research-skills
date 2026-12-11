# House conventions for scientific figures

The rules the house styles encode. Follow these when writing or adapting a
gnuplot script. They target two-column journal figures (Nature / PRL / PRB
family) but apply broadly.

## Output

- **PDF directly via `pdfcairo`.** Never the old `postscript eps` +
  `epstopdf`/`pstopdf` route (unreliable on modern macOS, worse text).
- The terminal, size and font come from the loaded `*.journal` style — do not
  re-`set terminal` in the figure script unless you are deliberately
  overriding it.

## Size & font

- Single-column width **86 mm**; default height ~60 mm (aspect ~0.7).
- **Helvetica** for journals; **Avenir Next** for presentations.
- Font size chosen so text renders at ~7–8 pt at final printed size — do not
  scale figures down in the manuscript; export at final size.

## Axis labels

- **Full words**, understandable across sub-fields: "Temperature (K)", not "T". An italic symbol may follow
  the words but is not required.
- **Every axis label has a unit.** For a dimensionless quantity the normalisation is the unit (house rule,
  Richard 2026-12-10): "Magnetisation ({M}/{M}_s)", "Exchange stiffness ({A}/{A}_0)", "Energy ({E}/{k}_B{T})",
  not a bare "Magnetisation". Pure numbers with no normalisation (a probability, a count, a speed-up) need none.
- **Units in round brackets** `( )`, following ISO — not square brackets
  (which denote operators in physics).
- **Variables and symbols in Times italic; label text in the journal sans
  (Helvetica).** This deliberate serif-variable / sans-label contrast is the
  house convention. Set variables with the explicit Times face,
  `{/Times-New-Roman-Italic M}`, so they render in Times regardless of the
  surrounding Helvetica label. Subscripts with `_`, e.g.
  `{/Times-New-Roman-Italic M}/{/Times-New-Roman-Italic M}_{/Times-New-Roman s}`.
  Greek via the symbol font: `{/Symbol m}_0{/Times-New-Roman-Italic H}` for
  μ₀H, `{/Symbol q}` for θ. (The short `{/:Italic M}` form renders
  Helvetica-oblique — same-font italic — so reach for it only when you
  deliberately want the variable in the label's own face rather than Times.)
- Number format: trim clutter with e.g. `set format y "%3.1f"`.
- **Clear space between the y-axis label and the tick labels** (house rule, Richard 2026-12-08): at least
  2.5 mm of white space at printed size between the widest y tick label and the y label (about one character
  at 11 pt nominal / 7-8 pt printed), clearly more than the gap between the tick labels and the axis. Never pull
  the label towards the axis: in gnuplot a **positive x offset on `set ylabel` is wrong** (`offset 0.5,0` leaves
  about 1 mm, which reads as cramped). Use `set ylabel "..." offset -0.5,0` (pdfcairo 11 pt: about 2.5 mm). For a
  right-hand `y2label` the sign flips (`offset 0.5,0`). With fixed `set lmargin at screen ...`, check that the
  label still lies inside the canvas: wide tick labels such as 10^{-10} push it out, so widen the left margin
  rather than shrinking the gap (a label pushed fully off the canvas leaves no trace, so look at every panel).
  matplotlib: `ax.yaxis.labelpad` of at least 7 pt.

## Axis limits

- Leave a **small gap beyond the outermost data** so points do not sit on the
  axis line (a point on the boundary is indistinguishable from the axis and
  can imply a limit the data do not reach).
- Use symmetric limits where the quantity is symmetric (e.g. hysteresis field).
- **Pad every axis beyond its first and last major tick by the same physical gap** (house rule,
  revised 2026-11-18). The y gap is 5 % of the y axis length at each end. The x gap is the same distance,
  so as a fraction of the x axis it is 5 % x (height/width): 3.75 % on a 4:3 figure, 3.5 % on the
  86 x 60 mm journal canvas. No tick sits in a corner where the axes meet, and all four gaps match.
  Choose the major ticks first, then set the range from them with the helpers in every `*.journal`:
  `set xrange [xpadlo(0,1000):xpadhi(0,1000)]`, `set yrange [ypadlo(0,1):ypadhi(0,1)]`, and
  `xlpadlo/xlpadhi`, `ylpadlo/ylpadhi` for log axes (padded in log space). The helpers read the canvas
  size from `padw`/`padh`; a script that changes the terminal size or draws a multiplot panel of another
  shape sets those first. The canvas aspect stands in for the plot-area aspect; on the examples the two
  gaps agree to within 5 % (about 0.1 mm). If data lie beyond the last tick, add a tick rather than an
  uneven gap. If the legend no longer fits inside the padded frame, move it outside
  (`set key outside top center horizontal`) rather than stretching an axis.
  In matplotlib, with `w, h` the axes size: `py = 0.05; px = 0.05*h/w`, then for each axis
  `pad = p/(1 - 2*p)*(t1 - t0); ax.set_xlim(t0 - pad, t1 + pad)` (in log10 space for log axes).
  This is padding of the range, not `set tics offset` (moving tick labels away from the axis is not wanted).

## Ticks

- **Always outward, non-mirrored** (`set tics out nomirror`, set by every `*.journal`). In a multiplot, `unset
  xtics`/`unset ytics` (e.g. for an image panel) followed by `set xtics ...` in a later panel restores gnuplot's
  defaults, ticks IN and mirrored. A `set tics out nomirror` issued while the tics are still unset does nothing,
  so put the options on the command that turns them back on: `set xtics 0, 200, 1200 out nomirror`,
  `set ytics 0, 0.2, 1 out nomirror`. Zoom into the top and right axes of the render to confirm. Check every panel of the rendered figure. Outward ticks never cross data near the axes, and the
  top and right axes stay clean.
- **Minor ticks** at the midpoint (`set mxtics 2`, `set mytics 2`) for finer
  value estimation without extra labels.
- **Log axes get the full set of minor ticks**, at 2-9 times each power of ten (`set mytics 10` /
  `set mxtics 10` in gnuplot; `LogLocator(subs=range(2, 10))` in matplotlib), not the midpoint rule above.

## Panel labels

- Multi-panel figures label each panel with a **bare bold lower-case letter, no brackets**: "a", "b", "c", never "(a)".
- **Larger than the figure text**: 14 pt bold as printed (about 1.3x the base font), placed above the top-left
  corner of each frame. gnuplot pdfcairo draws text at about 2/3 of its nominal size, so in gnuplot that is
  `font "Helvetica-Bold,21"`, e.g. `set label 1 "a" at graph -0.2, graph 1.08 font "Helvetica-Bold,21" front`
  (a nominal 14 there prints at about 9 pt and looks too small: Richard, 2026-12-08). PowerPoint or matplotlib
  figures use 14 pt directly. Leave room above the frame for the letter (it must not touch the canvas edge). Captions still refer to the panels as (a), (b) in the journal's style.
  (Richard, 2026-12-04.)

## Legend (key)

- Labels must be **readable without the caption** — describe the physical
  meaning ("6 mJ/cm²", "Dynamic, 8 nm dot"), not "data1".
- Default `top right`; move it when data occupy that corner (hysteresis loops
  usually take `top left`).
- **Guide lines and auxiliary elements get `notitle`** — the legend lists only
  distinct datasets.

## Guide lines & auxiliary styles

Every colour file defines a shared auxiliary numbering:

- `ls 100` — dashed grey guide line (zero axes, reference levels).
- `ls 101` — solid black line (fits / theory when a neutral colour is wanted).

Use `set xzeroaxis ls 100` / `set yzeroaxis ls 100` for zero references
(essential on hysteresis loops to read coercivity and remanence).

## Data series styling

- Series use `ls 1`–`ls 5` (extended `ls 6`–`ls 8`) from the loaded colour
  file. Each has a **distinct point shape** (● ▲ ■ ▼ ◆) as well as colour, so
  the figure survives greyscale printing.
- Reference `ls N` in plots (`w lp ls 2`) rather than hard-coding colours, so
  swapping the loaded colour file restyles the whole figure.
- Layer fits **below** data (plot the fit line first, points second).

## Fits

- State initial parameters and restrict the fit range to the physically valid
  region (e.g. below T_c for a Curie–Bloch fit) so tails do not bias it.
- Mask a function outside its valid domain with the ternary operator and an
  undefined value: `cond ? f(x) : 1/0`.
- `print` fitted parameters so they are captured in the run log.

## Reproducibility

- A figure must regenerate from its `.gpl` script + data files. No manual
  post-editing of the PDF.
- Keep styling in the shared `styles/` and `colours/` files; a script should
  contain only what is specific to that figure.
