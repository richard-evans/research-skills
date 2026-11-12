// scientific-visualisation / molecule.inc
//
// Atoms, bonds and vector arrows - the building blocks for any ball-and-
// stick diagram (molecules, crystal lattices, generic node-and-edge
// schematics). Include common.inc first.

// ---------------------------------------------------------------------
// Atom: a sphere with a texture. Thin wrapper, but use it (rather than a
// bare `sphere{}`) so every atom in a scene picks up the same finish
// vocabulary (sv_matte_finish / sv_metallic_finish / your own).
// ---------------------------------------------------------------------
#macro sv_atom(Centre, Radius, Colour, Finish)
   sphere { Centre, Radius texture { pigment { color Colour } finish { Finish } } }
#end

// ---------------------------------------------------------------------
// Bond: a cylinder between two atom centres, notched out where it enters
// each sphere so it sits flush against the surface rather than poking a
// visible stub through it.
//
// ZOffset pushes the whole bond slightly along -z (away from a camera on
// -z looking toward +z - see common.inc). Do this whenever a bond and a
// vector arrow might run near-parallel through the same region: without
// it the two coplanar surfaces z-fight, and worse, the bond can visibly
// slice into an arrowhead sitting on the same axis. 0.15-0.25 is enough to
// resolve it without being noticeable - it reads as the bond sitting very
// slightly "behind" the arrow, which is a small enough illusion that no
// one but you will ever notice it's there.
// ---------------------------------------------------------------------
#macro sv_bond(P1, P2, R1, R2, Radius, Colour, ZOffset)
   #local Off = <0, 0, -ZOffset>;
   difference {
      cylinder { P1 + Off, P2 + Off, Radius }
      sphere { P1 + Off, R1 }
      sphere { P2 + Off, R2 }
      texture { pigment { color Colour } finish { sv_matte_finish } }
   }
#end

// ---------------------------------------------------------------------
// Vector arrow: a cylinder+cone shaft centred on Centre, pointing along
// Dir (need not be normalised). Deliberately drawn piercing all the way
// through - the shaft extends behind the centre as well as in front, so a
// short "tail stub" pokes out the back of whatever sphere it's centred
// on. That's the same convention VAMPIRE's own POV-Ray output uses for
// spin arrows and it reads well: at a glance the far-side stub tells you
// there's more shaft "inside" the sphere, without needing a separate
// visual language for "this vector sits at this point."
//
// Scale sets overall arrow length (try ~1.6-2x the atom diameter it sits
// on); reduce it if arrowheads from neighbouring atoms are touching.
// ---------------------------------------------------------------------
#macro sv_arrow(Centre, Dir, Scale, Colour, Finish)
   #local D = vnormalize(Dir);
   union {
      cylinder {
         Centre + D*0.5*Scale, Centre - D*0.5*Scale, Scale*0.12
      }
      cone {
         Centre + D*0.5*1.6*Scale, 0.0
         Centre + D*0.5*Scale, Scale*0.2
      }
      texture { pigment { color Colour } finish { Finish } }
   }
#end
