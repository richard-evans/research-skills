// scientific-visualisation / common.inc
//
// Standard scene setup: white background with a real alpha channel, a soft
// 3-point diffuse light rig, and the finish presets everything else in this
// skill builds on. Include this first in every scene.
//
// GOTCHA (cost real time to find): pin #version 3.5 and assumed_gamma 2.0.
// #version 3.7 + assumed_gamma 1.0 silently produces a fully-opaque PNG even
// when rendering with +UA - no error, alpha channel just comes out all 255.
// If transparency ever mysteriously stops working, check this first before
// suspecting the +UA flag or the background statement.
#version 3.5;
#include "colors.inc"

global_settings { assumed_gamma 2.0 }
background { color rgb <1,1,1> } // white; renders transparent with +UA (see render.sh)

// Camera: simple front-on, square-friendly. Override CAM_DIST/CAM_ANGLE
// before including this file to zoom in/out; raising CAM_DIST while holding
// CAM_ANGLE fixed pulls the camera back for more headroom around the subject
// without changing perspective distortion. Location is on -z looking toward
// +z - if you free-hand a camera block instead of using this one, remember
// POV-Ray mirrors +x left/right depending on which side of the origin the
// camera sits on; this is the orientation where +x reads left-to-right as
// expected and lights below are positioned to match.
#ifndef (CAM_DIST) #declare CAM_DIST = 20; #end
#ifndef (CAM_ANGLE) #declare CAM_ANGLE = 32; #end
#ifndef (CAM_LOOKAT) #declare CAM_LOOKAT = <0,0,0>; #end
camera {
   location <0,0,-CAM_DIST> + CAM_LOOKAT
   look_at  CAM_LOOKAT
   sky      <0,1,0>
   angle    CAM_ANGLE
   right    x*image_width/image_height
}

// 3-point soft diffuse rig: one key light plus two dim shadowless fills.
// This is what makes renders look like polished, matte objects instead of
// the harsh single-point-light "plastic toy" look. Keep this rig (or a
// close variant) across every panel in a composed figure so they read as
// one family - a scene lit differently from its neighbours reads as a
// mismatched sticker even if the geometry style matches.
light_source { <14,16,-24> + CAM_LOOKAT color rgb <1,1,1>*0.80 }
light_source { <-16,10,-18> + CAM_LOOKAT color rgb <1,1,1>*0.32 shadowless }
light_source { <0,0,-40> + CAM_LOOKAT color rgb <1,1,1>*0.22 shadowless }

// Base finish parameters, reused by molecule.inc / wave.inc / glow.inc.
// Lower reflection + slightly raised ambient (vs. POV-Ray defaults) is what
// keeps spheres reading as matte/scientific rather than shiny plastic.
#declare sv_ref = 0.035;
#declare sv_dif = 0.88;
#declare sv_amb = 0.16;

#declare sv_matte_finish   = finish { reflection sv_ref diffuse sv_dif ambient sv_amb };
#declare sv_metallic_finish = finish {
   diffuse 0.75 ambient 0.12 reflection 0.10 specular 0.55 roughness 0.045
};
// A fully self-lit finish for glow layers - ignores scene lighting entirely,
// so the object reads as "emitting" rather than "reflecting". Pair with a
// transparent (rgbt) pigment and no_shadow for the classic soft-halo trick
// used throughout glow.inc.
#declare sv_glow_finish = finish { ambient 1.0 diffuse 0 reflection 0 specular 0 };

// Default random seed for wave.inc's jitter and any other stochastic touch
// (heat-grid-style position jitter, etc). Pass your own seed() if you need
// independent randomness across several macro calls in one scene.
#declare sv_seed = seed(20260917);
