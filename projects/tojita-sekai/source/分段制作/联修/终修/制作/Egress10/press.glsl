uniform sampler2D etch,bn,stellar,district,skerry,arcade,billow;
const vec3 indigo=vec3(.013,.035,.124), cobalt=vec3(.015,.151,.495),
  aquamarine=vec3(.07,.763,.912), rose=vec3(1.,.405,.507), ivory=vec3(1.,.966,.861);
float field(vec2 z){return textureLod(etch,z,1.).r;}
float paper(vec2 z){return textureLod(bn,z,0.).r-.5;}
float tooth(vec2 z){return (field(z*.53)-.5)*.016+(field(z*1.62)-.5)*.005+paper(z*3.75)*.002;}
vec2 mirrorUV(vec2 t){return 1.-abs(1.-mod(t,2.));}
float cut(float d){return ease(-.0015,.0015,d);}
float inside(vec2 z){return cut(.5-max(abs(z.x-.5),abs(z.y-.5)));}
vec4 crop(sampler2D s,vec2 z){vec4 a=texture(s,z);a.a*=inside(z);return a;}
float value(vec3 a){return dot(a,vec3(.24,.6,.16));}
vec3 ocean(vec2 z){return texture(skerry,mirrorUV(z)).rgb;}
vec3 dust(vec2 p,float t){
 vec3 a=texture(stellar,p*vec2(.33,.56)+vec2(.535+t*.00011,.48)).rgb;
 return vec3(.58,.78,1.)*dot(a,vec3(.65,1.32,1.33));
}
float dotInk(vec2 z,float v){
 vec2 k=turn(.36)*z*vec2(184.,190.);
 return ease(.58,.39,length(fract(k)-.5)+.31-v*.47);
}
vec3 ceramic(vec3 a,float d){
 float q=value(a);
 vec3 c=mix(indigo,cobalt,ease(.05,.47,q));
 c=mix(c,aquamarine,.81*ease(.42,.66,q));
 c=mix(c,milk,ease(.54,.88,q));
 return mix(c,a,d);
}
vec3 streak(vec2 z,float r){
 return (vec3(.57,.85,1.)*exp(-length(z)*5./r)+ivory*star(z,.6*r,.85)+
 vec3(.98,.8,.62)*thin(z.y,.0016)*exp(-abs(z.x)*2.7/r));
}
