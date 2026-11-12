#!/bin/bash
# scientific-visualisation / render.sh
#
# Thin wrapper around povray with this skill's conventions baked in:
# square-by-default resolution, decent antialiasing, and a real alpha
# channel (+UA) so the PNG drops onto a slide/page/figure without a visible
# white box. Also points POV-Ray's include-library path (+L) at this
# skill's assets/ directory, so any scene can `#include "common.inc"` (or
# molecule.inc / wave.inc / glow.inc / orientation_color.inc) without
# needing a local copy next to the .pov file.
#
# Usage: render.sh <scene.pov> [width] [height] [output.png]
# Defaults: 1200x1200, output named after the scene (scene.pov -> scene.png)
set -e

SCENE=$1
W=${2:-1200}
H=${3:-1200}
OUT=${4:-}

if [ -z "$SCENE" ]; then
  echo "Usage: render.sh <scene.pov> [width] [height] [output.png]" >&2
  exit 1
fi

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ASSETS="$HERE/assets"

ARGS=(-W"$W" -H"$H" +A0.15 +AM2 +UA +L"$ASSETS" "$SCENE")
if [ -n "$OUT" ]; then
  ARGS+=(+O"$OUT")
fi

povray "${ARGS[@]}"

if [ -z "$OUT" ]; then
  OUT="${SCENE%.pov}.png"
fi
echo "Rendered: $OUT"

python3 - "$OUT" <<'PYEOF'
import sys
try:
    from PIL import Image
    im = Image.open(sys.argv[1])
    if im.mode == "RGBA":
        a = im.getchannel("A")
        lo, hi = a.getextrema()
        if lo == hi == 255:
            print(f"WARNING: {sys.argv[1]} has alpha but it's uniformly opaque (255) - "
                  f"transparency probably isn't working (check #version/assumed_gamma "
                  f"in common.inc, see references/troubleshooting.md).", file=sys.stderr)
    else:
        print(f"WARNING: {sys.argv[1]} has no alpha channel (mode={im.mode}) - "
              f"did +UA get passed through?", file=sys.stderr)
except ImportError:
    pass
PYEOF
