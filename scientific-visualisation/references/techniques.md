# Technique reference

Full parameter reference for everything in `assets/`, with example calls.
`SKILL.md` has the quick-start and the design conventions; this file is for
when you need the exact signature or want to see another worked example.

## Contents
- [common.inc](#commoninc)
- [molecule.inc](#moleculeinc)
- [wave.inc](#waveinc)
- [glow.inc](#glowinc)
- [orientation_color.inc](#orientation_colorinc)
- [Composing a multi-panel figure](#composing-a-multi-panel-figure)
- [Building a lattice/grid](#building-a-latticegrid)

## common.inc

Sets `#version`, `assumed_gamma`, background, camera, lights, and the
shared finish declares (`sv_ref`/`sv_dif`/`sv_amb`,
`sv_matte_finish`/`sv_metallic_finish`/`sv_glow_finish`, `sv_seed`).

Customise the camera by declaring `CAM_DIST`, `CAM_ANGLE` and/or
`CAM_LOOKAT` **before** `#include "common.inc"` - they're read with
`#ifndef` so your values win if set, otherwise sensible defaults apply.

```pov
#declare CAM_DIST = 25;        // pull the camera back (more headroom)
#declare CAM_ANGLE = 15;       // narrower angle = more zoomed in
#declare CAM_LOOKAT = <2,0,0>; // off-centre framing
#include "common.inc"
```

`CAM_ANGLE` is POV-Ray's field-of-view in degrees. Counterintuitively,
*increasing* the angle zooms **out** (shows more of the scene) at fixed
`CAM_DIST` - it's the full angular width of the view, not a zoom-in factor.
If geometry is clipped by the frame edge, increase `CAM_ANGLE` (or
`CAM_DIST`, which has the same effect at fixed angle: moving the camera
further away while keeping the same angular width shows more of the
scene). There's no error when something is clipped - it just renders
outside the frame. Always look at the actual PNG.

## molecule.inc

```pov
sv_atom(Centre, Radius, Colour, Finish)
sv_bond(P1, P2, R1, R2, Radius, Colour, ZOffset)
sv_arrow(Centre, Dir, Scale, Colour, Finish)
```

`sv_atom` and `sv_bond` take an explicit `Finish`/nothing-implied so you
can mix matte and metallic atoms in one scene (e.g. `sv_matte_finish` from
common.inc, or your own `finish {...}` block). `sv_bond` always uses
`sv_matte_finish` - bonds read as physical rods, not a spin/vector to be
emphasised.

Example: three atoms with one bond and one arrow on the middle atom.

```pov
#include "common.inc"
#include "molecule.inc"

#declare A = <-2,0,0>;
#declare B = <0,0,0>;
#declare C = <2,0.3,0>;

sv_atom(A, 0.6, <0.5,0.16,0.51>, sv_matte_finish)
sv_atom(B, 0.6, <0.5,0.16,0.51>, sv_matte_finish)
sv_atom(C, 0.6, <0.68,0.68,0.68>, sv_matte_finish)

sv_bond(A, B, 0.6, 0.6, 0.08, <0.3,0.27,0.32>, 0.2)
sv_bond(B, C, 0.6, 0.6, 0.08, <0.3,0.27,0.32>, 0.2)

sv_arrow(B, <0,1,0>, 1.8, <0.87,0.84,0.85>, sv_matte_finish)
```

For a real structure with many atoms, generate bonds by distance rather
than hand-listing pairs:

```pov
// pseudo-code shape (POV-Ray SDL can't read arbitrary files at parse
// time without #fopen - for real datasets, generate the .pov/.inc text
// from Python/whatever produced your coordinates, rather than parsing
// coordinate files inside POV-Ray itself)
#declare i = 0;
#while (i < NumAtoms)
   #declare j = i + 1;
   #while (j < NumAtoms)
      #if (vlength(Pos[j] - Pos[i]) < BOND_CUTOFF)
         sv_bond(Pos[i], Pos[j], R[i], R[j], 0.08, BondColour, 0.2)
      #end
      #declare j = j + 1;
   #end
   #declare i = i + 1;
#end
```

In practice it's usually easier to compute the bond list in whatever
language produced your coordinates (Python, etc.) and emit a flat list of
`sv_bond(...)` calls directly into the generated `.pov`/`.inc` text, rather
than doing O(N^2) distance checks inside POV-Ray's own SDL.

## wave.inc

```pov
sv_wave_tube(P1, P2, Amp, Freq, TaperEnds, Jit, TrimStart, TrimEnd,
             Radius, Colour, Glow, RandSeed)
```

Two usage patterns cover almost everything:

**Open propagating wave** (a signal travelling through space - light,
sound, a generic oscillation): `TaperEnds = false`, `Jit = 0`,
`TrimStart = TrimEnd = 0`, `Glow = false`.

```pov
sv_wave_tube(<-6,0,0>, <5,0,0>, 1.7, 3.4, false, 0, 0, 0, 0.16,
             <0.82,0.04,0.04>, false, sv_seed)
```
(`Freq` here is cycles across the *whole* P1-P2 span - for a wavelength
`W` over a span of length `L`, use `Freq = L/W`.)

**Fuzzy connector between two fixed objects** (an abstract force,
correlation, coupling - not a physical bond): `TaperEnds = true` so the
amplitude eases to zero right at each object's surface, a small `Jit`
(~1-3% of `Amp`) for texture, nonzero `TrimStart`/`TrimEnd` (usually the
two objects' radii) so the tube starts/ends flush, `Glow = true`.

```pov
sv_wave_tube(A, B, 0.5, 1.8, true, 0.012, RadiusA*0.92, RadiusB*0.92,
             0.055, <0.3,0.8,0.3>, true, sv_seed)
```

Vary `Freq` (and optionally `Amp`) across multiple connectors in the same
scene so they don't look like copies of one shape stamped down repeatedly.

`Jit` is per-sample-point independent random noise - keep it small.
Above about 3-5% of `Amp` the cubic spline can't smooth it into a curve
any more and it starts looking like a jagged zigzag instead of a soft
wave; most of the "fuzzy" look should come from the glow halo, not from
path noise.

## glow.inc

```pov
sv_glow_sphere(Centre, Radius, Colour, CoreFinish)
```

Layers two increasingly transparent, self-lit (`ambient 1`, no shadow)
spheres around a normally-textured core. Use a `CoreFinish` with
raised ambient (e.g. `finish { ambient 0.85 diffuse 0.35 }`) if you want
the core itself to look independently "hot", or `sv_matte_finish` if you
just want a warm-coloured object with a soft aura around it.

The same three-layer trick works for any shape, not just spheres - see
how `wave.inc`'s `Glow` option applies it to a `sphere_sweep` tube instead
(three concentric sphere_sweeps at increasing radius/transparency along
the same point array). If you need to glow something else (a box, a
torus, an arbitrary mesh), copy that pattern: render the shape normally,
then render 2-3 inflated, increasingly-transparent, `ambient 1`/`no_shadow`
copies of the same shape around it.

## orientation_color.inc

```pov
sv_colour_wheel(theta, phi)          // theta, phi already known, in degrees
sv_orientation_colour(sx, sy, sz)    // from a raw direction vector
```

Maps azimuthal angle to one of three well-separated hues (red/green/blue
family boundaries at 0/120/240 degrees) and polar angle to lightness. Use
this instead of a smooth rainbow colourmap whenever *direction itself* is
the data point you want a viewer to read off at a glance - three distinct
hues are far more legible than a continuous gradient, especially for
anyone colour-blind.

```pov
#include "common.inc"
#include "molecule.inc"
#include "orientation_color.inc"

// colour an arrow by its own direction
#declare Dir = <0.866, -0.5, 0>;
sv_arrow(<0,0,0>, Dir, 2.0, sv_orientation_colour(Dir.x, Dir.y, Dir.z).x, sv_matte_finish)
```

Wait - `sv_orientation_colour` returns a `pigment{}` block, not a colour
vector, so use it directly as a texture pigment rather than trying to
extract a colour from it:

```pov
union {
   cylinder { <0,-0.9,0>, <0,0.9,0>, 0.15 }
   cone { <0,0.9,0>, 0.3 <0,1.4,0>, 0.0 }
   texture { pigment { sv_orientation_colour(Dir.x, Dir.y, Dir.z) } finish { sv_matte_finish } }
}
```

(This is exactly what `sv_arrow` does internally if you pass it a plain
colour instead - if you want per-arrow orientation colouring, build the
union directly as above rather than through `sv_arrow`, which expects a
flat `Colour` vector, not a pigment.)

## Composing a multi-panel figure

When several renders need to sit together in one figure (a grid of
states, a before/after pair, a hub-and-spoke composition):

- Keep `common.inc`'s camera framing (angle/distance relative to subject
  size) and lighting *identical* across every panel, even if the subject
  size differs slightly - re-derive `CAM_DIST` proportionally rather than
  eyeballing each panel separately, or the family will look subtly
  inconsistent even though no single panel looks wrong on its own.
- Render everything at the same resolution and aspect ratio.
- Do the actual multi-panel layout (arrows between panels, labels,
  captions) in your document/slide tool, not inside POV-Ray - POV-Ray
  renders are for the individual clean panels; composition, connecting
  arrows and text belong in Keynote/PowerPoint/LaTeX/whatever you're
  assembling the final figure in, where they stay editable.

## Building a lattice/grid

`thermal_grid.pov` has the full pattern: nested loops over grid indices,
a small random jitter added to each position, and a value (there,
distance from centre) driving a colour ramp. The same shape generalises
to: defect maps, sampling diagrams, any "mostly-ordered-but-not-quite"
visualisation. The two things worth keeping from that pattern:
- Compute the "ideal" (unperturbed) position first, then add jitter - so
  you can always answer "how far is this from where it should be."
- Use one seeded random stream (`sv_seed`, or your own `seed()`) for
  reproducible output - re-running the same scene should give you the
  same jitter, not a new random arrangement each time.
