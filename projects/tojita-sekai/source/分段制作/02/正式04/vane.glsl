// The wind switch is a slotted enamel blade carried on a bolted, two-tone pedestal.
vec3 vane(vec3 c,vec2 p,vec2 base,float size,float roll,float angle,float extension){
 vec2 pt=turn(roll)*(p-base)/size;
 float aa=.83/size;
 // Test the whole swept silhouette, including both tips of the fork.
 float yy=pt.y;
 float xx=abs(pt.x);
 vec3 blue=mix(vec3(.062,.109,.302),vec3(.294,.429,.743),cut(-.033,.033,pt.x));
 float w=.033+.029*cut(-.23,-.06,yy);
 c=mix(c,blue,box(yy,-1.-extension,.0,aa)*cut(w+aa,w-aa,xx));
 c=mix(c,pale,band(pt.x-.022,.006,aa)*box(yy,-1.-extension,-.092,aa));
 c=mix(c,blue,box(yy,-.103,.0,aa)*cut(.133+aa,.133-aa,xx));
 c=mix(c,paper,box(yy,-.104,-.084,aa)*cut(.123+aa,.123-aa,xx));
 vec2 v=turn(angle)*(pt+vec2(0.,1.+extension));
 float d=length(v);
 float a=v.x,b=v.y;
 float edge=max(max(-.844-a,a-.378),max(abs(b)-(.057-.188*a),-.699-a-.67*abs(b)));
 float slit=box(a,-.524,-.238,aa)*band(b,.024,aa);
 float blade=cut(aa,-aa,edge)*(1.-slit);
 vec3 coat=mix(vec3(.815,.109,.248),vec3(1.,.516,.56),cut(.125,-.084,b));
 coat+=.097*noise(vec2(a,b)*71.);
 coat=mix(coat,paper,cut(-.024,-.009,edge)*step(b,.01));
 coat=mix(coat,paper,band(a+.568,.012,aa));
 c=mix(c,coat,blade);
 float counter=length(v-vec2(.322,0.));
 c=mix(c,blue,cut(.073+aa,.073-aa,counter));
 c=mix(c,pale,.65*band(counter-.052,.007,aa));
 c=mix(c,blue,cut(.143+aa,.143-aa,d));
 c=mix(c,paper,band(d-.105,.013,aa));
 c=mix(c,pink,cut(.053+aa,.053-aa,d));
 return c;
}
