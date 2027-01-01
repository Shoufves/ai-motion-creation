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
 float open=e(1079.,1135.);
 float joint=p.x+.178*p.y-1146.;
 float fleck=lum(texture(skyPic,vec2(.594+p.x*.000089,.113+.000676*p.y)).rgb);
 joint+=open*(1.33*fleck-1.23+1.22*box(p.y,178.,348.,.95));
 float area=cut(2.,-.6,joint);
 float slipY=(51.*delay-11.*creep+7.*e(1099.,1111.))*area;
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
 float sweep=box(p.y-.11*joint,-421.+834.*delay,4.+844.*delay,179.);
 float glint=lum(texture(skyPic,vec2(.521-joint*.0014,.113+p.y*.00068)).rgb);
 c=mix(c,paper,sunLine*(.83-.47*open*(1.-glint)));
 vec3 depth=mix(vec3(.054,.106,.301),vec3(.537,.59,.784),.43*glint+.39*sweep);
 c=mix(c,depth,lip*.74);
 c=mix(c,vec3(.793,.856,.962),.67*sweep*box(joint,-4.2,-.8,1.2)*open);
 c=mix(c,paper,sweep*.16*glint*open*box(joint,-17.,11.,46.));
 return c;
}
