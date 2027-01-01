// The last blue frame becomes a piece of the far enclosure, in perspective.
vec3 faceOfDay(vec2 p){
 float snap=e(2737.,2784.);
 float soak=e(2751.,2865.);
 float pace=.69*snap+.31*soak;
 float angle=.413*snap+.408*soak, slope=.336*soak;
 vec2 pin=vec2(800.-266.*pace-112.*soak,450.-219.*soak);
 float roll=.225*sin(pi*pace)-.127*soak;
 float truck=4.281*e(2836.,2869.);
 pin+=turn(-roll)*vec2(truck*1363./37.,0.);
 vec2 v=turn(roll)*(p-pin);
 float a=sin(angle),b=cos(angle),g=sin(slope),h=cos(slope);
 vec3 X=vec3(b,0.,-a),Y=vec3(-a*g,h,-b*g),Z=vec3(a*h,g,b*h);
 float focal=1363.;
 vec3 eye=-Z*(7.+16.*snap+14.*soak)+X*truck;
 vec3 ray=Z+(X*v.x+Y*v.y)/focal;
 float limit=-eye.z/max(.0001,ray.z);
 vec2 m=(eye+limit*ray).xy;
 vec2 location=m*(1363./7.)+plate*.5;
 vec3 c=enamelWall(m,2.,.184+.19*cut(2.,14.,m.y));
 float d=max(abs(m.x)-4.562,abs(m.y)-2.553);
 if(d<.0){
    vec3 illusion=inBlue(location);
    vec2 tile=abs(fract((m+.32)*vec2(.65,1.111))-.5);
    illusion*=1.-.371*cut(.015,.001,min(tile.x,tile.y))*e(2740.,2759.);
    c=mix(illusion,c,.16*snap);
 }else{
    float seam=mod(m.x+4.561,9.122);
    float rail=mod(m.y+2.56,5.12);
    c=mix(c,stone(m*251.,.33),.737*cut(.061,.02,min(seam,rail)));
    c=mix(c,dark,band(d-.08,.082,.007));
    c=mix(c,vec3(.991,.611,.577),.61*band(d-.209,.044,.008));
 }
 float shade=m.x+4.92+7.33*soak+.429*m.y-10.*(1.-snap);
 float shadow=box(shade,2.,4.67,.061);
 c*=1.-shadow*vec3(.571,.492,.29);
 // A flying buttress meets the wall in each unprinted bay.
 for(int i=-3;i<=4;i++){
    float j=float(i);
    float x=4.732+9.122*j-(i==-1?1.065:0.);
    vec3 hit; int face;
    if(slab(eye,ray,vec3(x,-123.,-1.21),vec3(x+.71,123.,.0),limit,hit,face)){
       vec2 st=vec2(hit.x+hit.z,hit.y);
       c=enamelWall(st,1.,face==0?.827:.092);
       c=mix(c,dark,.79*box(mod(st.y,5.12),2.34,2.65,.016));
    }
    if(slab(eye,ray,vec3(x-.076,3.5,-5.14),vec3(x+.83,117.,.0),limit,hit,face)){
       c=bridgePaint(hit,face,3.5);
    }
 }
 vec3 hit;int face;
 if(slab(eye,ray,vec3(11.,-123.,-147.),vec3(12.,117.,0.),limit,hit,face)){
    vec2 lateral=vec2(-hit.z,hit.y);
    float grooves=mod(lateral.x+1.35,6.21);
    c=enamelWall(lateral,5.,.709);
    c=mix(c,print(texture(organ,fold(lateral*.039)).rgb,dark,pale),.832*box(grooves,.687,1.29,.031));
    c=mix(c,paper,.57*band(grooves-.558,.031,.015));
    c=mix(c,vec3(.898,.898,.97),cut(-4.,-46.,hit.z)*.73);
 }
 if(slab(eye,ray,vec3(-28.,3.5,-5.4),vec3(2.36,3.73,-4.41),limit,hit,face)){
   c=bridgePaint(hit,face,3.5);
   if(face==1)c*=1.-.336*box(mod(hit.x+hit.z*.407+.92,9.122),.0,2.51,.11);
   if(hit.x>2.07&&hit.x<2.36)c=pink;
 }
 vec3 foot=vec3(1.972,3.5,-5.17)-eye;
 float z=dot(foot,Z);
 vec2 at=pin+turn(-roll)*vec2(dot(foot,X),dot(foot,Y))*focal/z;
 float tall=.66*focal/z;
 vec2 pos=turn(roll)*(p-at)/tall;
 if(z<limit+.08){
   c=mix(c,dark,.63*capsule(pos,vec2(-.142,0.),vec2(.286,.021)));
   c=over(c,chosen(pos,.36,.371));
 }
 // The near side of the canyon crosses the lens several times faster than its back.
 for(int i=0;i<1;i++){
    vec3 wall=vec3(-7.15-8.26*float(i),0.,-10.41-8.07*float(i));
    if(slab(eye,ray,wall-vec3(.52,50.,.87),wall+vec3(.52,50.,.87),limit,hit,face)){
       vec2 st=vec2(hit.x-hit.z,hit.y);
       c=enamelWall(st*.483,2.,.894);
       float lip=face==0?wall.z+.87-hit.z:wall.x+.52-hit.x;
       c=mix(c,vec3(.968,.812,.795),.88*band(lip-.05,.028,.009));
    }
 }
 return c;
}
vec3 scene(vec2 p){
 if(f<2865.)return faceOfDay(p);
 return gorgeView(p);
}
vec4 cliffLetter(vec2 p){
 float enter=e(2851.,2873.);
 float part=e(2927.,2945.);
 vec2 q=(p-vec2(999.,117.))/vec2(456.,398.);
 float top=step(q.y+.029*q.x,.396);
 q.x+=((1.-enter)*.44+part*.319)*(1.-2.*top);
 return vec4(paper,glyph(2,q)*e(2859.,2869.)*(1.-e(2931.,2945.)));
}
vec4 marks(vec2 p,vec3 c){
 if(f<2859.){
    float j=e(2737.,2794.);
    vec2 a=vec2(951.,75.)+vec2(-24.,-4.)*j;
    vec2 q=(p-a)/vec2(298.);
    return vec4(mix(paper,dark,cut(1306.,1308.,p.x+.28*p.y+484.*e(2745.,2766.))),glyph(1,q)*e(2722.,2731.)*(1.-e(2810.,2822.)));
 }
 return cliffLetter(p);
}
