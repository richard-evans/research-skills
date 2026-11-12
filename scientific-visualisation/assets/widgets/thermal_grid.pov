// Widget: an NxN lattice with small positional deviations from perfect
// order, glowing hot at the centre fading to cool at the edges. Built for
// "heat/thermal disorder" but the pattern (jittered grid + glow + a
// distance-based colour ramp) generalises to any "disorder/noise/energy
// injected into an ordered lattice" icon.
#declare CAM_DIST = 22;
#declare CAM_ANGLE = 30;
#include "common.inc"
#include "glow.inc"

#declare NGRID = 5;
#declare SPACING = 1.9;
#declare SPHERE_R = 0.62;
#declare JITTER = 0.5;        // 0 = perfect grid; ~0.25-0.5*SPACING reads as "disordered"
#declare OFF = -(NGRID-1)*SPACING/2;

// Colour ramp: hottest (centre) -> mid -> coolest (edge). Swap freely for
// a non-thermal ramp (e.g. a density or activity gradient).
#macro sv_ramp_colour(d) // d: 0 (hottest) -> 1 (coolest)
   #local hot  = <1.0, 0.85, 0.25>;
   #local mid  = <0.95, 0.35, 0.05>;
   #local cool = <0.78, 0.12, 0.05>;
   #local result = mid;
   #if (d < 0.5)
      #local result = hot + (mid-hot)*(d/0.5);
   #else
      #local result = mid + (cool-mid)*((d-0.5)/0.5);
   #end
   result
#end

#declare maxd = sqrt(2)*(NGRID-1)*SPACING/2;
#declare ix = 0;
#while (ix < NGRID)
   #declare iy = 0;
   #while (iy < NGRID)
      #declare px = OFF + ix*SPACING + JITTER*(2*rand(sv_seed)-1);
      #declare py = OFF + iy*SPACING + JITTER*(2*rand(sv_seed)-1);
      #declare pz = JITTER*0.6*(2*rand(sv_seed)-1);
      #declare d = sqrt(pow(OFF+ix*SPACING,2) + pow(OFF+iy*SPACING,2)) / maxd;
      #declare col = sv_ramp_colour(d);

      sv_glow_sphere(<px,py,pz>, SPHERE_R, col,
         finish { ambient 0.85 diffuse 0.35 reflection 0.02 specular 0.3 roughness 0.06 })

      #declare iy = iy + 1;
   #end
   #declare ix = ix + 1;
#end
