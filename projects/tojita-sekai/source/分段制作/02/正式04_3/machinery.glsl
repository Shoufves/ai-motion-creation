// Coordinates shared with the trough: +y down and +z along the supply canal.
vec3 motorMetal(vec2 q,float value){
 vec3 paint=texture(hinge,vec2(.5,.4)+.53*(fold(q*vec2(.17,.33))-.5)).rgb;
 return mix(vec3(.027,.074,.262),vec3(.997,.969,.939),value)+.467*(paint-vec3(.592,.663,.832));
}

// The aperture sees the same 3D chamber that the camera is about to enter.
vec3 flywheel(vec2 p,float z0){
 vec4 casting=texture(rainMap,uv);
 vec3 c=channel(p);
 return mix(c,casting.rgb,casting.a);
}
vec3 damp(vec3 c,vec2 p){
 float amount=e(2149.,2180.)*(1.-e(2371.,2430.));
 if(amount<.00001)return c;
 float y=lum(c);
 vec3 grey=mix(vec3(.095,.148,.257),vec3(.988,.978,.944),sat(1.028*y));
 float garden=e(2220.,2298.);
 float cyan=sat(4.6*(c.g-c.r))*sat(9.*(c.b-c.g)+.58);
 float living=sat(4.*max(c.r-c.g,c.g-c.b));
 float strength=(.239+.105*garden+.12*cyan)*(1.-.737*living);
 vec3 pigment=mix(c,grey,strength);
 pigment+=vec3(.011,.024,.013)*(1.-y)*garden;
 pigment+=vec3(-.016,.013,.011)*garden*cyan;
 pigment=mix(pigment,vec3(.75,.815,.834),.052*garden+.086*cyan);
 float darkroom=(1.-cut(357.,870.,p.x))*e(2184.,2196.)*(1.-e(2234.,2247.));
 pigment=mix(pigment,vec3(.093,.176,.325),darkroom*.697);
 return mix(c,pigment,amount);
}
