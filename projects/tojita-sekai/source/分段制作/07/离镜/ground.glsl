#version 330
uniform sampler2D ocean,sky,cirrus,town,street,rim,cliff,kiln,slope,bough,brine,glass,grain,harbour;
uniform float f;
in vec2 pos;
out vec4 rgb;
const float TAU=6.283185307;
const float PI=3.141592654;
const vec3 vellum=vec3(1.,.992,.941), white=vec3(.99,1.,1.);
const vec3 ice=vec3(.68,.852,1.), china=vec3(.256,.561,.983);
const vec3 ink=vec3(.017,.046,.158), lead=vec3(.038,.118,.376);
const vec3 cobalt=vec3(.044,.211,.719), mauve=vec3(.493,.433,.74);
const vec3 mint=vec3(.021,.883,.798), vermilion=vec3(1.,.176,.33);
float sat(float n){return clamp(n,0.,1.);}
float sq(float n){return n*n;}
float atF(float x,float start,float end){return sat((x-start)/(end-start));}
float phase(float start,float end){return atF(f,start,end);}
float ease(float start,float end){return smoothstep(start,end,f);}
float hit(float start,float length){return 1.-pow(1.-phase(start-.36,start+length),2.68);}
float drive(float end,float span){return pow(phase(end-span,end),2.37);}
float beat(float n){return 8283.5+8.780487805*n;}
float mark(float n){return hit(beat(n),5.5);}
float hit8(float n){return hit(beat(n),2.87);}
float smoothSign(float n){
    float dd=clamp(.59*fwidth(n),.0009,.016);
    return smoothstep(-dd,dd,n);
}
float stroke(float x,float w){return smoothSign(w-abs(x));}
vec2 rot(vec2 p,float a){float s=sin(a),c=cos(a);return mat2(c,-s,s,c)*p;}
vec2 flip(vec2 uv){return 1.-abs(fract(uv*.5)*2.-1.);}
float dust(vec2 q){return texture(grain,q).r-.51;}
float hash(float h){return fract(sin(h*736.153)*14872.947);}
float four(vec2 q){
    vec2 d=sqrt(abs(q));
    return 1.-sq(d.x+d.y);
}
vec3 tone(float value,vec3 lo,vec3 mid,vec3 hi){
    return mix(mix(lo,mid,smoothstep(.049,.584,value)),hi,smoothstep(.47,.918,value));
}
float stipple(vec2 p,float val){
    vec2 d=rot(p,.31)*77.;
    float r=length(fract(d)-.5);
    return smoothstep(.0,.13,.087+.68*val-r);
}
vec3 print3(float value,vec3 lo,vec3 mid,vec3 hi){
    return tone(mix(value,stipple(pos,value),.127),lo,mid,hi);
}
float cloud(vec2 p){return texture(sky,flip(p)).r;}
float cotton(vec2 p){return texture(cirrus,flip(p)).r;}
float stone(vec2 p){return texture(cliff,flip(p)).r;}
float sea(vec2 p){return texture(ocean,flip(p)).r;}
vec3 spark(vec3 base,vec2 p,float size,float axis,float flare){
    vec2 v=rot(p,axis)/max(.0001,size);
    float r=length(v);
    float d=four(v*vec2(.87,1.26));
    float gleam=exp(-2.1*r)+.16*exp(-.56*r);
    vec3 col=base+gleam*vec3(.31,.59,.73)*flare;
    col=mix(col,mint,smoothSign(d+.38)*.75);
    col=mix(col,white,smoothSign(d+.136));
    col+=vec3(.37,.65,.74)*exp(-8.*abs(v.y)-.81*abs(v.x))*flare;
    return col;
}
vec3 plate(vec2 p,vec3 hi){
    float light=cloud(p);
    float back=cotton(p+vec2(.24,.08));
    return print3(.19+.42*back+.49*light,lead,china,hi);
}
vec3 glaze(float u,float shadow,vec3 hue){
    vec3 body=mix(ink,lead,smoothstep(-.92,.7,u));
    body=mix(body,hue,smoothstep(-.72,-.24,u)*(1.-smoothstep(.09,.16,u)));
    body=mix(body,ice,smoothstep(.21,.35,u));
    body=mix(body,vellum,smoothstep(.32,.42,u));
    body=mix(body,white,stroke(u+.812,.083));
    body=mix(body,ink,stroke(u-.71,.045));
    return mix(body,ink,.39*shadow);
}
vec3 coast(vec2 uv,bool night){
    vec3 img=texture(harbour,flip(uv)).rgb;
    float l=dot(img,vec3(.24,.68,.08));
    vec3 print0=print3(l,ink,cobalt,vellum);
    if(night)return print3(.98*l-.13,ink,lead,china);
    return mix(img,print0,.54);
}
// Triangular spires of the seaside town, also used in reverse on the press.
vec3 spire(vec3 bg,vec2 uv,float alt,vec3 hue){
    float t=uv.y;
    float m=sat(t);
    float off=uv.x-.18*m*m;
    float w=.026+.34*pow(1.-m,1.74)+.048*(1.-m);
    float g=abs(off)-w;
    float dry=dust(vec2(uv.x*2.5,uv.y*.66));
    float stroke0=.018*dry;
    float seam=off/w;
    float architecture=texture(kiln,flip(vec2(.4+.84*uv.x,.93-.89*uv.y))).r;
    float relief=texture(slope,flip(vec2(.61+uv.x*1.38,.98-.91*uv.y))).r;
    float two=step(.1,alt);
    vec3 ink0=print3(.17+.36*architecture+.47*relief,lead,china,white);
    vec3 face=mix(ink0,vellum,smoothSign(-seam)*.76);
    face=mix(face,ink,.91*smoothSign(seam-.27));
    face=mix(face,hue,.9*stroke(seam-.21,.066));
    float register=fract(m*13.74+alt*3.);
    face=mix(face,ice,.68*stroke(register-.94,.035)*smoothSign(seam-.38));
    face=mix(face,ink,stroke(g+.012,.006));
    vec3 col=mix(bg,face,smoothSign(-g+stroke0)*smoothSign(1.-t)*smoothSign(t+.015));
    return col;
}
void finish(vec3 col){
    vec2 p=pos;
    float grain0=dust(p*vec2(.59,.48));
    rgb=vec4(col+grain0*.043+.006*sin(1079.*p.y),1.);
}
