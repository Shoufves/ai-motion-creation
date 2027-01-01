uniform sampler2D bay,azure,chasm,shell,spine,depthTex,reflection,beauty,petal,flow,lightMap,stencil,figure,around;
uniform mat3 rot,pose;
uniform vec3 lens,eye,origin;
uniform vec2 wh,hub;
uniform float f,miles;
uniform bool shipPass,flip;
const vec3 ivory=vec3(1.,.962,.909), midnight=vec3(.024,.056,.184);
const vec3 cobalt=vec3(.029,.176,.65), vermilion=vec3(1.,.203,.219);
const float pi=3.14159265;
const vec3 incoming=vec3(.842,1.,.594);
float ss(float a,float b,float x){float z=clamp((x-a)/(b-a),0.,1.);return z*z*(3.-2.*z);}
float window(float a,float b,float c,float d,float x){return ss(a,b,x)*ss(d,c,x);}
float lum(vec3 c){return dot(c,vec3(.245,.685,.07));}
vec2 along(vec2 pt,float w){return mat2(cos(w),-sin(w),sin(w),cos(w))*pt;}
vec3 sky(vec3 D){
    vec3 d=normalize(D);
    float t=atan(d.x,d.z),h=asin(clamp(d.y,-1.,1.));
    vec2 uv=vec2(.516+.398*sin(1.47*t-.415),.452-.646*h);
    vec3 blue=texture(azure,vec2(.367+.294*sin(1.42*t+.1),.855-.524*h)).rgb;
    vec3 cloud=texture(bay,clamp(uv,vec2(.001),vec2(.999,.449))).rgb;
    vec3 c=mix(cloud,mix(cloud*vec3(.81,.946,1.08),blue,ss(.295,1.,h)),ss(.03,.58,h));
    c=mix(c,blue,ss(.472,.77,h));
    c+=vec3(.243,.156,.092)*pow(max(0.,dot(d,normalize(vec3(.72,.28,.82)))),33.);
    return c;
}
vec3 shadowCoord(vec3 p){
    vec3 q=p-p.y*incoming;
    return vec3(q.x/92.+.5,q.z/144.+.345,.867-p.y/116.);
}
float shade(vec3 p){
    vec3 t=shadowCoord(p);
    float v=0.;
    for(int i=0;i<4;i++){
        vec2 d=vec2((i%2)-1,i/2-1)+.5;
        float a=texture(lightMap,t.xy+d/1536.).r;
        v+=.25*ss(.00051,.00099,t.z-a);
    }
    return 1.-v*ss(.5,.413,max(abs(t.x-.5),abs(t.y-.5)));
}
vec3 pixelRay(vec2 p){return transpose(rot)*vec3((p-lens.xy)/lens.z,1.);}

uniform mat3 followRot;
uniform vec3 nextLens,nextEye;
uniform float velocity;
vec2 speed(vec3 local, vec2 tc){
    vec3 w=followRot*(local-nextEye);
    vec2 z=(w.xy*nextLens.z/max(.12,w.z)+nextLens.xy)/vec2(1600.,900.)-tc;
    return z*min(1.,.128/max(.001,length(z)));
}
