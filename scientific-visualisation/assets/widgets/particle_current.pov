// Widget: a row of particles carrying a vector property (spin, charge,
// momentum...) drifting in a flow direction. Originally built for
// spin-polarised electrical current (gold spheres + spin arrows + a flow
// arrow) but the pattern generalises to any "stream of N labelled
// particles moving one way" icon.
#declare CAM_DIST = 20;
#declare CAM_ANGLE = 34;
#include "common.inc"
#include "molecule.inc"

#declare N = 5;
#declare SPACING = 2.4;
#declare SPHERE_R = 0.75;
#declare XOFF = -(N-1)*SPACING/2;

#declare PARTICLE_COLOUR = <0.72, 0.49, 0.04>; // gold; swap for your own material
#declare VECTOR_COLOUR = <0.12, 0.16, 0.55>;   // e.g. spin/charge marker colour
#declare ARROW_SCALE = 1.9;

#declare i = 0;
#while (i < N)
   #declare cx = XOFF + i*SPACING;
   sv_atom(<cx,0,0>, SPHERE_R, PARTICLE_COLOUR, sv_metallic_finish)
   sv_arrow(<cx,0,0>, <0,1,0>, ARROW_SCALE, VECTOR_COLOUR, sv_matte_finish)
   #declare i = i + 1;
#end

// bold flow-direction arrow beneath the row
#declare FLOW_Y = -2.6;
#declare FLOW_X0 = XOFF - 0.6;
#declare FLOW_X1 = XOFF + (N-1)*SPACING - 1.1;
cylinder {
   <FLOW_X0, FLOW_Y, 0>, <FLOW_X1, FLOW_Y, 0>, 0.14
   pigment { color rgb <0.25,0.25,0.25> }
   finish { sv_matte_finish }
}
cone {
   <FLOW_X1, FLOW_Y, 0>, 0.34
   <FLOW_X1 + 0.85, FLOW_Y, 0>, 0.0
   pigment { color rgb <0.25,0.25,0.25> }
   finish { sv_matte_finish }
}
