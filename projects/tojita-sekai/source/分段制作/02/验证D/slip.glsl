// The shadow of one counterweight travels left, stalls over the bearing
// and splits across the lagging panel. Paint exists only once.
float braceCast(vec2 q,float blur){
 float f0=blur*(1.+.0011*abs(q.x));
 float u=q.x,v=q.y;
 // Long tapered pressed box beam, second tie, gusset and its cutout.
 float bearing=box(u,-118.,26.,f0)*box(v,-863.,963.,f0);
 float shoulder=box(v+.055*u,-45.,76.,f0)*cut(-110.-f0,-110.+f0,u);
 float flange=box(v-.354*u,69.,96.,f0)*cut(-88.-f0,-88.+f0,u);
 float gusset=box(v+.027*u,-117.,146.,f0)*box(u,-144.,186.,f0);
 gusset*=cut(316.+f0,316.-f0,abs(u-17.)+.81*abs(v)*1.73);
 float tie=box(v-.794*u,91.,138.,f0)*cut(255.+f0,255.-f0,u);
 float brace=max(max(gusset,max(shoulder,flange)),max(bearing,tie));
 float cutout=box(u,-84.,-29.,f0)*box(v,-547.,-141.,f0);
 float chamfer=cut(191.+f0,191.-f0,distance(vec2(-131.,71.),q*vec2(1.21,1.83)));
 float boss=chamfer*box(u,-182.,-41.,f0);
 float bend=box(u-.15*v,103.,132.,f0)*box(v,-73.,55.,f0);
 return max(boss,max(.0,brace-cutout-.77*bend));
}
float axlePrint(vec2 q,float blur){
 return .65*braceCast(q,blur*1.37)+.35*braceCast(q+vec2(-7.,13.),blur*4.);
}
vec3 slip(vec2 p,vec3 normal){
 float wind=e(1051.,1116.);
 float delay=e(1076.,1118.);
 float creep=e(1118.,1144.);
 float joint=p.x+.178*p.y-1146.;
 float area=cut(2.,-.6,joint);
 float slipY=(59.*delay-14.*creep)*area;
 vec2 q=p-vec2(-.178,1.)*slipY*cut(-720.,-144.,joint);
 vec3 paint=texture(skyPic,q/vec2(1600.,900.)).rgb;
 paint=mix(paint,mix(vec3(.071,.194,.52),paper,lum(paint)),.41);
 vec2 at=vec2(2180.-951.*wind-217.*creep,122.+155.*wind+83.*creep);
 vec2 pos=turn(.252+.255*wind)*(q-at);
 pos.y*=1.176;
 float sh=axlePrint(pos,8.5);
 vec3 c=mix(normal,paint,delay*cut(-735.,-166.,joint)*area*cut(-5.,113.,p.y));
 c=mix(c,mix(vec3(.037,.053,.228),vec3(.26,.394,.72),lum(c)),.57*sh);
 float lip=cut(-2.-delay*19.,-.2,joint)*area*delay;
 float sunLine=box(joint,0.,3.+4.*delay,1.1)*e(1061.,1091.);
 c=mix(c,paper,sunLine*.83);
 c*=1.-.55*lip;
 return c;
}
