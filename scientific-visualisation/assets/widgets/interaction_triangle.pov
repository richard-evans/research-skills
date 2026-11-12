// Widget: N objects joined by fuzzy oscillating "interaction" lines, for
// representing an abstract coupling (exchange, force, correlation,
// influence...) rather than a physical bond - the wavy, glowing line reads
// as "something acts between these," distinct from molecule.inc's rigid
// sv_bond. Built for 3 atoms on a slightly distorted triangle; the
// fuzzy_wave calls generalise to any N and any arrangement.
#declare CAM_DIST = 20;
#declare CAM_ANGLE = 40;
#include "common.inc"
#include "molecule.inc"
#include "wave.inc"

#declare SPHERE_R = 0.85;
#declare A = <0.0, 2.35, 0.0>;
#declare B = <-2.15, -1.35, 0.0>;
#declare C = <2.35, -1.70, 0.15>; // deliberately not a perfect equilateral
                                   // triangle - a hand-perturbed arrangement
                                   // reads as "real system," a perfect one
                                   // reads as "generic clip art"

#declare NODE_COLOUR = <0.12, 0.55, 0.20>;
#declare LINK_COLOUR = <0.30, 0.80, 0.30>;

sv_atom(A, SPHERE_R, NODE_COLOUR, sv_matte_finish)
sv_atom(B, SPHERE_R, NODE_COLOUR, sv_matte_finish)
sv_atom(C, SPHERE_R, NODE_COLOUR, sv_matte_finish)

// TaperEnds=true (flush with each sphere) + small Jit + Glow=true is the
// "fuzzy abstract interaction" recipe - vary Freq per edge so the three
// links don't look like copies of one shape, echoing that exchange,
// anisotropy and DMI are physically distinct couplings even though this
// icon draws them with one visual language.
sv_wave_tube(A, B, 0.5, 1.8, true, 0.012, SPHERE_R*0.92, SPHERE_R*0.92, 0.055, LINK_COLOUR, true, sv_seed)
sv_wave_tube(B, C, 0.5, 2.0, true, 0.012, SPHERE_R*0.92, SPHERE_R*0.92, 0.055, LINK_COLOUR, true, sv_seed)
sv_wave_tube(C, A, 0.5, 1.6, true, 0.012, SPHERE_R*0.92, SPHERE_R*0.92, 0.055, LINK_COLOUR, true, sv_seed)
