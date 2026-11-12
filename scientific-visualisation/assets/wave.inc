// scientific-visualisation / wave.inc
//
// A single macro for two related things that turned out to be the same
// underlying shape: a propagating light wave, and a "fuzzy" abstract
// coupling/interaction line between two objects. Both are a sine-modulated
// tube; they differ only in whether the amplitude is constant (a wave
// travelling through open space) or tapers to zero at both ends (a
// connector that must sit flush against whatever it's joining).
//
// Assumes the path lies roughly in a plane perpendicular to +z (i.e. a
// "2D" icon-style scene, which covers almost everything this skill is for -
// see common.inc's camera). For a genuinely 3D wiggling path you'd need a
// custom perpendicular basis; this macro will pick *a* perpendicular for
// you via the +z cross product, which is wrong once your path runs
// parallel to z.
//
// Include common.inc first (uses sv_glow_finish).

// P1, P2        - endpoints of the path
// Amp           - perpendicular oscillation amplitude
// Freq          - number of full oscillation cycles along the path
// TaperEnds     - true: amplitude eases to 0 at both ends (sin envelope) -
//                 use for a connector between two fixed objects.
//                 false: constant amplitude throughout - use for an
//                 open-ended travelling wave.
// Jit           - per-point random perpendicular jitter magnitude (0 = a
//                 perfectly clean sine curve; a small amount, ~2-5% of
//                 Amp, is what makes a connector read as "fuzzy" energy
//                 rather than a rigid spring - the multi-layer glow below
//                 does most of that work though, so keep Jit small or the
//                 spline starts looking jagged instead of soft)
// TrimStart/End - shorten the path by this distance at each end, e.g. by
//                 the radius of the sphere it should start/end flush
//                 against. 0 for an open-ended wave.
// Radius        - core tube radius
// Colour        - core tube colour (an rgb vector)
// Glow          - true to add a 3-layer soft halo around the tube (see
//                 glow.inc for the same trick applied to spheres) - this
//                 is usually what you want for anything representing an
//                 abstract field/interaction rather than a physical rod
// RandSeed      - a seed() value; pass sv_seed (from common.inc) unless
//                 you need independent randomness. Only consulted if
//                 Jit > 0.
#macro sv_wave_tube(P1, P2, Amp, Freq, TaperEnds, Jit, TrimStart, TrimEnd, Radius, Colour, Glow, RandSeed)
   #local Dir = vnormalize(P2 - P1);
   #local Perp = vcross(Dir, <0,0,1>);
   #if (vlength(Perp) < 0.001)
      #local Perp = vcross(Dir, <0,1,0>);
   #end
   #local Perp = vnormalize(Perp);
   #local Full = vlength(P2 - P1);
   #local Tstart = TrimStart / Full;
   #local Tend = 1 - (TrimEnd / Full);
   #local N = 64;

   #local Pts = array[N+1]
   #local idx = 0;
   #while (idx <= N)
      #local frac = idx/N;
      #local along = Tstart + (Tend-Tstart)*frac;
      #if (TaperEnds)
         #local envelope = sin(pi*frac);
      #else
         #local envelope = 1;
      #end
      #local wob = Amp*envelope*sin(2*pi*Freq*frac);
      #if (Jit > 0)
         #local wob = wob + Jit*envelope*(2*rand(RandSeed)-1);
      #end
      #local Pts[idx] = P1 + Dir*along*Full + Perp*wob;
      #local idx = idx + 1;
   #end

   sphere_sweep {
      cubic_spline, N+1,
      #local idx = 0;
      #while (idx <= N)
         Pts[idx], Radius
         #local idx = idx + 1;
      #end
      texture { pigment { color Colour } finish { diffuse 0.75 ambient 0.25 specular 0.4 roughness 0.05 } }
   }

   #if (Glow)
      #local layer = 0;
      #while (layer < 3)
         #local rad = Radius + 0.09 + layer*0.09;
         #local trans = 0.15 + layer*0.30;
         sphere_sweep {
            cubic_spline, N+1,
            #local idx = 0;
            #while (idx <= N)
               Pts[idx], rad
               #local idx = idx + 1;
            #end
            texture {
               pigment { color rgbt <Colour.red, Colour.green, Colour.blue, trans> }
               finish { sv_glow_finish }
            }
            no_shadow
         }
         #local layer = layer + 1;
      #end
   #end
#end
