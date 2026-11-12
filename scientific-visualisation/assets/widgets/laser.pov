// Widget: a propagating wave pulse (light, sound, any oscillating signal),
// drawn as a single field line with a propagation-direction arrow.
//
// Parameters you'll actually want to change per use:
#declare CAM_DIST = 20;
#declare CAM_ANGLE = 41; // wide enough that the arrowhead doesn't clip - if
                          // you lengthen XEND/XSTART, widen this too
#include "common.inc"
#include "wave.inc"

#declare AMP = 1.7;          // oscillation amplitude
#declare WAVELEN = 3.2;      // distance per full cycle
#declare XSTART = -6.0;
#declare XEND = 5.0;
#declare TUBE_R = 0.16;
#declare WAVE_COLOUR = <0.82, 0.04, 0.04>; // red = light; change for other signals

sv_wave_tube(
   <XSTART, 0, 0>, <XEND, 0, 0>,
   AMP, (XEND-XSTART)/WAVELEN, /* TaperEnds */ false, /* Jit */ 0,
   /* TrimStart/End */ 0, 0,
   TUBE_R, WAVE_COLOUR, /* Glow */ false, sv_seed
)

// straight dashed propagation axis through the middle
#declare dash_len = 0.45;
#declare gap_len = 0.35;
#declare xpos = XSTART - 0.3;
#while (xpos < XEND + 0.5)
   cylinder {
      <xpos, 0, 0>, <min(xpos+dash_len, XEND+0.5), 0, 0>, 0.035
      pigment { color rgb <0.45,0.45,0.45> }
      finish { sv_matte_finish }
   }
   #declare xpos = xpos + dash_len + gap_len;
#end

// propagation-direction arrowhead at the leading edge
cone {
   <XEND+1.5, 0, 0>, 0.0
   <XEND+0.4, 0, 0>, 0.5
   pigment { color rgb <0.2,0.2,0.2> }
   finish { sv_matte_finish }
}
cylinder {
   <XEND+0.4, 0, 0>, <XEND+1.1, 0, 0>, 0.05
   pigment { color rgb <0.2,0.2,0.2> }
   finish { sv_matte_finish }
}
