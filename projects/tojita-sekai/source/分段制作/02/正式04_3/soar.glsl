// Two opposing lips form a lens. Only their intersection can see the blue print.
vec3 valves(vec2 p,vec3 air){
 float crush=e(2418.,2488.);
 float intake=e(2498.,2564.);
 float lift=e(2540.,2595.);
 vec2 ctr=vec2(761.+179.*intake,443.-33.*intake);
 vec2 v=turn(.224-.143*intake-.081*lift)*(p-ctr);
 float sx=1.-.945*lift;
 vec2 h=v*sx;
 float opening=181.+123.*intake;
 float x=h.x;
 // Offset cylindrical shutters. A narrow, readable peep appears before flight.
 float upper=h.y+opening-.000669*pow(abs(x+128.-123.*intake),2.)+978.*(1.-crush);
 float lower=-h.y+opening-.000618*pow(abs(x-78.+74.*intake),2.)+1028.*(1.-e(2429.,2492.));
 float edge=min(upper,lower);
 portEdge=-edge;
 float inside=cut(-1.25,1.25,edge);
 float trace=abs(upper)<abs(lower)?upper:lower;
 vec2 pos=h*.0037;
 float isUp=step(upper,lower);
 vec3 wall=enamelWall(pos,1.+isUp,.167+.394*isUp);
 wall=mix(wall,vec3(.818,.865,.968),.45);
 float stripe=-edge;
 float rib=abs(fract((h.x-304.*isUp)*.0021)-.5);
 wall=mix(wall,motorMetal(pos,.517),.52*cut(.164,.15,rib)*cut(176.,214.,stripe));
 wall=mix(wall,vec3(.15,.244,.543),box(stripe,0.,44.,1.));
 wall=mix(wall,vec3(.988,.546,.531),box(stripe,49.,61.,1.)*box(x,396.,833.,.91));
 wall=mix(wall,paper,band(stripe-14.,2.8,.96));
 wall=mix(wall,motorMetal(pos,.218),box(stripe,98.,142.,.87)*cut(56.,177.,abs(x)));
 float bore=e(2438.,2479.);
 vec3 view=mix(air,inBlue(p),bore);
 return mix(wall,view,inside);
}
// The outer pier and drive train share the z=0 intake plane.
vec3 inlet(vec2 p){
 if(f<2161.)return carrier(p);
 float turnIn=e(2166.,2191.);
 float s=r(2166.,2190.);
 float dist=23.3*(1.-s)+.02;
 vec2 ctr=vec2(2164.-1364.*turnIn,332.+118.*turnIn);
 float roll=-.081-.159*turnIn;
 vec2 local=turn(roll)*(p-ctr);
 vec2 plane=local/863.*dist;
 float ridge=abs(plane.x);
 portEdge=plane.x+6.463;
 float throat=max(max(ridge-5.73,abs(plane.y)-4.06),ridge+.717*abs(plane.y)-7.71);
 if(throat<.0){
    vec2 deep=plane+local*1.24/863.;
    float d=max(max(abs(deep.x)-5.73,abs(deep.y)-4.06),abs(deep.x)+.717*abs(deep.y)-7.71);
    if(d<0.)return flywheel(plate*.5+turn(.24)*local,dist);
    float run=throat/(throat-d);
    return motorMetal(vec2(deep.x+deep.y,run),.13+.18*run)+.24*band(run-.71,.027,.011);
 }
 if(plane.x< -7.741||plane.y< -6.452)return carrier(p);
 vec3 ceramic=enamelWall(plane*.39,2.,.16+.44*cut(-5.,2.,plane.y));
 vec2 tx=vec2(.591,.107)+.38*fold(plane*.164);
 vec3 openWorks=texture(hullMap,tx).rgb;
 vec3 c=mix(ceramic,openWorks,box(plane.x,-7.508,-6.457,.021));
 c=mix(c,vec3(.18,.28,.56),band(plane.y+5.8,.167,.024));
 c=mix(c,motorMetal(plane,.23),cut(.68,.661,throat));
 c=mix(c,motorMetal(plane,.823),band(throat-.626,.096,.008));
 c=mix(c,pink,band(throat-.876,.037,.013));
 c=mix(c,pale,.65*cut(5.,31.,dist));
 return c;
}
vec3 wellScene(vec2 p){
 if(f<2191.)return inlet(p);
 if(f<2268.)return flywheel(p,0.);
 if(f<2392.)return channel(p);
 if(f<2594.)return valves(p,flutes(p));
 return inBlue(p);
}
vec3 scene(vec2 p){
 vec3 c=wellScene(p);
 return damp(c,p);
}
vec4 marks(vec2 p,vec3 c){
 if(f>=2723.)return vec4(paper,glyph(1,(p-vec2(951.,75.))/vec2(298.))*e(2722.,2731.));
 if(f<2594.||f>2695.)return vec4(0.);
 float inStroke=e(2594.,2606.);
 float lift=e(2622.,2684.);
 float release=e(2661.,2696.);
 vec2 ctr=vec2(696.-285.*lift,407.-.8*lift);
 vec2 size=vec2(211.,223.)*(1.+.71*lift);
 vec2 q=(p-ctr)/size+.5;
 // The top and lower body take separate currents as the air opens.
 float top=cut(.522,.455,q.y);
 q.x+=((1.-inStroke)*.092+release*release*.94)*(2.*top-1.);
 float m=glyph(0,q)*inStroke*(1.-release);
 return vec4(paper,m);
}
