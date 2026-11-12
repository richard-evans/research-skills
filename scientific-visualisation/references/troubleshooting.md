# Troubleshooting

Specific gotchas hit while building this skill's own widgets. POV-Ray's
parser is usually honest about *where* something broke but not about
*why* it looks wrong to someone reasoning like a normal programmer -
that's what this file is for.

## Alpha channel comes out fully opaque (255 everywhere), no error

This is the single most time-costly bug hit while building this skill.
`+UA` (render with alpha) silently does nothing useful if the scene uses
`#version 3.7` with `assumed_gamma 1.0`. No warning, no error - the PNG
just comes out with a real `RGBA` mode but the alpha channel is uniformly
255, so it looks and behaves like a fully opaque white background.

**Fix:** use `#version 3.5` and `assumed_gamma 2.0` (what `common.inc`
already sets). If you ever change those two lines, re-verify transparency
before trusting a render - `scripts/render.sh` does this automatically
and will print a warning, but if you call `povray` directly, check with:

```python
from PIL import Image
a = Image.open("out.png").getchannel("A")
print(a.getextrema())  # should NOT be (255, 255)
```

## Parse error pointing at a token that looks like a normal variable name

POV-Ray's SDL reserves more identifiers than you'd expect from a
"scripting language" mental model. Hit so far: `t` and `jitter` as local
variable names both produce a parse error (`Expected 'identifier or
expression'` / `Expected 'undeclared identifier'`) pointing at a
*different* line than the actual declaration, which makes it look like
the bug is somewhere else. If a `#local X = ...;` line errors and the
right-hand side looks fine, suspect the name `X` itself first - rename it
(`t` -> `tt`, `jitter` -> `jit`) before debugging anything else.

## Camera mirrors left/right (arrow points the wrong way, text/asymmetric geometry reversed)

POV-Ray doesn't enforce a single "forward" convention - whether +x reads
left-to-right in the final image depends on which side of the look-at
point the camera sits. `common.inc` places the camera at `-z` looking
toward the origin/`CAM_LOOKAT`, which gives the expected left-to-right +x
mapping *for that specific setup*. If you hand-write your own `camera{}`
block instead of using `common.inc`, and something asymmetric (an arrow,
a numeral, a distinctive silhouette) comes out mirrored, flip the
camera's `location` to the other side of the look-at point (and move the
light rig to match - lights defined relative to the camera side will
otherwise light the subject from behind).

## `sphere_sweep` built from a `#while` loop with a points array

Building a smooth curve (a wave, a cable, any hand-parameterised path)
works well as: fill a `#local Pts = array[N+1]` with `#local Pts[i] = ...`
inside a `#while` loop, then feed `sphere_sweep { cubic_spline, N+1, Pts[0],
R, Pts[1], R, ... }` via a second loop over the same array. Two things
that matter:

- Declare the array with `#local`, not `#declare`, if this is happening
  inside a macro - `#declare` is global and while it happens to still
  work for a single call, it invites bugs if the macro is ever called
  recursively or the array size changes between calls.
- A macro can "return" a value by ending with a bare expression/identifier
  (no trailing statement after it) - but every `#local`/`#declare` before
  that point still needs its semicolon regardless of language-version
  settings. A common mistake is writing conditional branches that each
  end in a bare parenthesised expression (trying to make the `#if/#else`
  itself "return" a value) - that doesn't reliably parse. Instead, assign
  to a named local in each branch and return the bare name at the end:

  ```pov
  #macro pick_colour(d)
     #local result = <0,0,0>;
     #if (d < 0.5)
        #local result = <1,0,0>;
     #else
        #local result = <0,0,1>;
     #end
     result
  #end
  ```

## Geometry clipped by the frame, with no error

POV-Ray never warns you that an object extends past the camera's field of
view - it just isn't in the image. This is easy to miss on a quick glance
since the *rest* of the scene still looks fine. After any change to
geometry extent (a longer wave, a wider arrow, more grid rows), actually
look at the full rendered PNG at real size before considering it done -
don't just check that it rendered without a parser error.

## General workflow tip

Iterate at low resolution with light antialiasing first
(`render.sh scene.pov 400 400`), and only bump to final resolution
(`1200`+, or higher for print) once the composition and colours are
right. A 1200x1200 render with glow/transparency effects can take several
seconds to tens of seconds; a 400x400 preview is near-instant and catches
the same layout/clipping/colour problems.
