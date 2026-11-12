// scientific-visualisation / glow.inc
//
// The "fake bloom" trick used for anything that should read as glowing/hot/
// energetic rather than solidly lit: a normally-lit core plus 2-3 larger,
// increasingly transparent, fully self-lit (ambient 1, no shadow) spheres
// around it. POV-Ray has no true bloom/emission-to-surroundings post
// effect without radiosity or media, so this layered-halo fake is the
// practical way to get the look at render speed with a plain scene.
//
// Include common.inc first (uses sv_glow_finish).

// Centre, Radius - the core object
// Colour         - glow colour (also used for the core unless CoreColour
//                  differs - see sv_glow_sphere_2tone)
// CoreFinish     - finish for the core sphere (use sv_matte_finish for a
//                  "warm coloured object" look, or a finish with high
//                  ambient/low diffuse like `finish { ambient 0.85 diffuse
//                  0.35 }` if the core itself should look self-lit too)
#macro sv_glow_sphere(Centre, Radius, Colour, CoreFinish)
   sphere {
      Centre, Radius*1.7
      pigment { color rgbt <Colour.red, Colour.green, Colour.blue, 0.88> }
      finish { sv_glow_finish }
      no_shadow
   }
   sphere {
      Centre, Radius*1.25
      pigment { color rgbt <Colour.red, Colour.green, Colour.blue, 0.70> }
      finish { sv_glow_finish }
      no_shadow
   }
   sphere {
      Centre, Radius
      texture { pigment { color Colour } finish { CoreFinish } }
   }
#end
