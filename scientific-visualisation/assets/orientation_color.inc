// scientific-visualisation / orientation_color.inc
//
// Maps a 3D direction to a colour: azimuthal angle (theta, angle from +x in
// the xy-plane) sets hue on a 3-way red/green/blue wheel, polar angle (phi,
// angle from +z) sets lightness/darkness. Originally built for colouring
// atomic spin vectors by their in-plane angle + out-of-plane canting, but
// the same trick is useful for anything where direction *is* the data:
// crystallographic orientation maps, flow/velocity direction, phase angle
// in a periodic process, polarisation angle. If you find yourself reaching
// for a rainbow colourmap to encode "which way is this vector pointing" or
// "what phase is this at", this is usually the more legible choice - three
// well-separated hues at 0/120/240 degrees read distinctly even to a
// colour-blind viewer, which a smooth rainbow gradient does not.
//
// (c) R F L Evans 2014, generalised for scientific-visualisation skill.

#macro sv_colour_wheel(theta, phi) // theta: degrees from +x, 0-360. phi: degrees from +z, 0-180.
   #declare rr=1.0;
   #declare gg=1.0;
   #declare bb=1.0;

   #switch(theta)
   #range(0,120)
     #declare sf=2.-abs(60-theta)/60.0;
     #declare rr=sf*(1-(theta/120.0));
     #declare gg=sf*((theta/120.0));
     #declare bb=0.0;
   #break
   #range(120,240)
     #declare sf=2.-abs(180-theta)/60.0;
     #declare rr=0.0;
     #declare gg=sf*(1-((theta-120)/120.0));
     #declare bb=sf*(theta-120)/120.0;
   #break
   #range(240,360)
     #declare sf=2.0-abs(300-theta)/60.0;
     #declare rr=sf*(theta-240.)/120.0;
     #declare gg=0.0;
     #declare bb=sf*(1-((theta-240)/120.0));
   #end

   #declare rfactor=pow(cos(phi*pi/180),7);

   #switch(phi)
     #range(0,90)
       #declare factor=rfactor;
       #switch(rr) #range(0,factor) #declare rr=factor; #end
       #switch(gg) #range(0,factor) #declare gg=factor; #end
       #switch(bb) #range(0,factor) #declare bb=factor; #end
     #break
     #range(90,180)
       #declare factor=1.+rfactor;
       #switch(rr) #range(factor,10) #declare rr=factor; #end
       #switch(gg) #range(factor,10) #declare gg=factor; #end
       #switch(bb) #range(factor,10) #declare bb=factor; #end
     #end

   #switch(rr) #range(1,10) #declare rr=1.0; #end
   #switch(gg) #range(1,10) #declare gg=1.0; #end
   #switch(bb) #range(1,10) #declare bb=1.0; #end

   pigment { color rgb <rr gg bb> }
#end

// Convenience: colour directly from an (sx,sy,sz) direction vector, as
// you'd get from simulation output. Small delta on sx keeps atan2 well-
// defined for a vector pointing along -x.
#macro sv_orientation_colour(sx, sy, sz)
   #local delta = 0.01;
   #local ang = atan2(sy, sx+delta);
   #local theta = 180.0*(ang+pi)/pi;
   #local phi = 180.0*acos(sz)/pi;
   sv_colour_wheel(theta, phi)
#end
