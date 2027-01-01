#version 330
in vec2 uv;
layout(location=0) out vec4 color;
layout(location=1) out vec4 clean;
layout(location=2) out vec4 ink;
uniform float f, travel, cycle;
uniform vec4 steps;
uniform sampler2D turnPic,mural,gorge,crater,water,cliff,shoe,eyeArt,terrace,far,snow,flower,chamber,stem,actor,typeMap;
#define skyPic mural
const vec2 plate=vec2(1600.,900.);
const vec3 paper=vec3(.976,.972,.952),dark=vec3(.024,.047,.294),cobalt=vec3(.044,.22,.812),pale=vec3(.727,.802,.945),pink=vec3(.947,.467,.56);
const float pi=3.14159265;
float sat(float t){return clamp(t,0.,1.);}
float cut(float a,float b,float t){float u=sat((t-a)/(b-a));return u*u*(3.-2.*u);}
float e(float a,float b){return cut(a,b,f);}
float r(float a,float b){return sat((f-a)/(b-a));}
float box(float x,float a,float b,float w){return cut(a-w,a+w,x)*cut(b+w,b-w,x);}
float band(float x,float w,float d){return cut(w+d,w-d,abs(x));}
float lum(vec3 c){return dot(c,vec3(.299,.587,.114));}
float dust(vec2 q){vec3 t=fract(vec3(q.xyx)*.1031);t+=dot(t,t.yzx+33.33);return fract((t.x+t.y)*t.z)-.5;}
mat2 turn(float a){float s=sin(a),c=cos(a);return mat2(c,s,-s,c);}
vec3 over(vec3 rgb,vec4 art){return rgb*(1.-art.a)+art.rgb;}
vec4 crop(sampler2D src,vec2 q){return texture(src,clamp(q,.0001,.9999))*float(min(q.x,q.y)>0.&&max(q.x,q.y)<1.);}
vec2 fold(vec2 p){return abs(fract(p*.5+.5)*2.-1.);}
vec3 print(vec3 a,vec3 ink,vec3 stock){
 return mix(ink,stock,cut(.08,.965,lum(a)));
}
vec3 pigment(vec2 u){
 vec3 c=texture(mural,fold(u)).rgb;
 return mix(c,mix(vec3(.071,.194,.52),paper,lum(c)),.41);
}
vec3 outside(vec2 q){
 vec2 u=vec2(q.x*.64+.0017*(f-1200.),q.y*.52+.132);
 float cloud=lum(texture(mural,fold(u)).rgb);
 float b=lum(texture(mural,fold(vec2(.97-u.x*.72+.0025*f,.9-.47*u.y))).rgb);
 vec3 paint=mix(vec3(.022,.121,.596),vec3(.011,.658,.969),sat(q.y*.95+.045+b*.21));
 paint=mix(paint,vec3(.75,.954,1.),cut(.59,1.05,cloud)*.46);
 return paint+vec3(.065,.078,.083)*cut(.89,.99,b);
}
vec3 paperSnow(vec2 p){
 float l=lum(texture(snow,fold(.37+p*vec2(.00072,.0013))).rgb);
 float grain=dust(floor(p*.64));
 return mix(vec3(.726,.79,.95),paper,clamp(l*1.13+.17+.036*grain,.0,1.));
}
float noise(vec2 p){
 vec2 i=floor(p);vec2 t=fract(p);t=t*t*(3.-2.*t);
 return mix(mix(dust(i),dust(i+vec2(1,0)),t.x),mix(dust(i+vec2(0,1)),dust(i+1.),t.x),t.y);
}
vec3 stone(vec2 p,float v){
 vec3 b=texture(cliff,fold(p*vec2(.00065,.00122))).rgb;
 vec3 c=mix(vec3(.028,.065,.208),vec3(.63,.72,.923),v);
 return c+(.28+.29*v)*(lum(b)-.78)+.035*noise(p*.021)+.017*noise(p*.095);
}
float capsule(vec2 p,vec2 c,vec2 sz){vec2 d=(p-c)/sz;return cut(1.,.23,dot(d,d));}
vec3 figureAt(vec3 c,vec2 p,vec2 at,float height,float air,float dir,float ax,float k,float horizon){
 vec2 offset=(p-at)*vec2(dir,1.)/height;
 // Undo the camera projection of the support line, not the portrait plane above it.
 float x=offset.x/max(.22,ax-offset.x*k);
 vec2 feet=vec2(x,offset.y*(1.+x*k)+(at.y-horizon)*x*k/height);
 offset=mix(offset,feet,cut(-.48,-.056,offset.y));
 for(int i=0;i<2;i++){
   vec2 st=i==0?steps.xy:steps.zw;
   c=mix(c,dark,(.58-5.*st.y)*capsule(offset,vec2(st.x+.019,.001),vec2(.073,.011+st.y*.16)));
 }
 vec2 a=offset*700.+vec2(400.,735.);
 vec4 t=crop(actor,a/800.);
 vec2 proj=vec2(offset.x-offset.y*2.38,-offset.y*6.25);
 vec4 shade=crop(actor,(proj*700.+vec2(400.,735.))/800.);
 c=mix(c,dark,.26*shade.a*cut(.158,.121,offset.y)*cut(-.003,.0,offset.y));
 vec3 tint=t.rgb/max(t.a,.004);
 float light=cut(.13,.91,lum(tint));
 tint=mix(tint,vec3(.961,.974,1.),light*cut(.35,.03,lum(c))*.67);
 tint=mix(tint,mix(pale,c,.32),air);
 tint+=vec3(-.063,-.031,.026)*cut(.71,.92,lum(c))*cut(.89,.76,lum(tint));
 tint=mix(tint,vec3(.476,.562,.784),.87*cut(.68,.90,lum(c))*light*cut(-.59,-.81,offset.y));
 tint+=.052*cut(.36,.10,lum(c));
 return mix(c,tint,t.a);
}
