#version 330
in vec2 uv;
out vec4 pixel;
uniform sampler2D Lid,Loam,Coves,Bloom,LastDe,Stratum,Nebula,Flurry,Perigee,Letters;
uniform sampler2D Banks,Needles,Wakes;
uniform float f,W,yaw;
uniform vec4 cam,air,pivot;
const vec2 sz=vec2(1.77777778,1.);
const vec3 white=vec3(.98,.993,1.),night=vec3(.014,.043,.17),blue=vec3(.025,.15,.5),ice=vec3(.31,.93,.985),rose=vec3(1.,.23,.45);
const float PI=3.14159265359;
float ss(float a,float b,float v){float t=clamp((v-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}
float sq(float x){return x*x;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float lum(vec3 c){return dot(c,vec3(.26,.67,.07));}
float hash(vec2 p){
    vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);
}
vec2 ping(vec2 t){return 1.-abs(mod(t,2.)-1.);}
vec4 plate(sampler2D tex,vec2 t){
    vec4 r=texture(tex,t);
    if(any(lessThan(t,vec2(0.)))||any(greaterThan(t,vec2(1.))))return vec4(0.);
    return r;
}
vec3 over(vec3 c,vec4 a){return c*(1.-a.a)+a.rgb;}
vec4 recolor(vec4 a,vec3 c){return vec4(c*a.a,a.a);}
float glyph(vec2 p,int id,vec2 o,float scale){
    vec2 t=(p-o)/scale+.5;
    if(any(greaterThan(abs(t-.5),vec2(.5))))return 0.;
    return textureLod(Letters,(vec2(id%8,id/8)+t)/8.,clamp(log2(256.*sz.x/(scale*W)),0.,4.)).r;
}
vec3 paper(vec3 c){return clamp(c+(hash(floor(uv*vec2(1920.,1080.)))-.5)*.013,0.,1.);}
vec3 mist(vec3 c,vec2 q,int id,vec3 col){
    vec3 a=plate(Flurry,q+vec2(.5,id==0?.25:.75)).rgb*ss(.24,.155,abs(q.y));
    float v=clamp(1.8*lum(a),0.,1.);
    return mix(c,mix(a*1.38,col,.54),v);
}
vec3 skyfield(vec2 p,vec4 field,float t,float sunpower){
    float bank=field.x, hz=field.y, sunpos=field.z;
    vec2 q=rot(-bank)*p;
    float lens=.875;
    vec3 rd=normalize(vec3(q,lens));
    float radius=1.,alt=.039+field.w;
    float ha=acos(1./(1.+alt));
    float dip=ha-atan(hz/lens);
    vec3 axis=vec3(0.,cos(dip),sin(dip));
    vec3 up=vec3(0.,-sin(dip),cos(dip));
    float mu=dot(rd,axis),d=mu-sin(ha);
    d*=1.+max(0.,alt-.225)*2.85;
    vec2 background=q*vec2(.32,.53)+vec2(.56+.042*sin(.4*t),.49+.21*hz);
    vec3 cloud=texture(Nebula,ping(background)).rgb;
    vec3 space=cloud*vec3(.63,.98,1.25)+night*.55;
    float warm=exp(-3.8*sq(q.x-sunpos));
    float flair=exp(-46.*sq(q.x-sunpos));
    space+=vec3(.024,.14,.44)*exp(-3.6*abs(d));
    space=mix(space,vec3(.045,.45,.98),exp(-18.*abs(d))*.68);
    space=mix(space,mix(vec3(.47,.94,1.),vec3(1.,.86,.97),warm),exp(-49.*abs(d)));
    float z=(1.+alt)*(mu-sqrt(max(0.,mu*mu-sq(sin(ha)))));
    vec2 ground=z*vec2(rd.x,dot(up,rd));
    vec2 a=rot(.48-.21*sin(t*.28))*ground+vec2(t*.023,t*.034);
    vec2 uv1=a*vec2(.84,2.06)+vec2(.31,.74);
    vec2 uv2=rot(.36)*a*vec2(2.56,5.9)+vec2(.82,.72+t*.018);
    vec3 main=texture(Stratum,ping(uv1)).rgb;
    vec3 secondary=texture(Stratum,ping(uv2)).rgb;
    vec3 small=texture(Stratum,ping(a*vec2(6.2,14.6)+vec2(t*.073,.5))).rgb;
    float j=lum(main),k=lum(secondary);
    vec3 sky=mix(vec3(.07,.26,.66),vec3(.15,.65,.96),k);
    sky=mix(sky,secondary*.92,ss(.55,.85,k)*.83);
    sky=mix(sky,mix(main,vec3(.8,.93,1.),.22)*(.84+.17*lum(small)),ss(.41,.69,j));
    sky=mix(sky,white*vec3(1.,.985,.97),ss(.66,.97,j)*.88);
    sky=mix(sky,vec3(.58,.86,1.),.52*exp(-13.*max(.0,d)));
    sky=mix(sky,white,.97*exp(-70.*max(.0,d)));
    vec3 c=mix(space,sky,ss(-.0008,.0008,d));
    c+=vec3(.64,.64,.7)*exp(-680.*abs(d));
    c+=vec3(.24,.12,.075)*warm*exp(-12.*abs(d));
    c+=sunpower*flair*exp(-18.*abs(d))*vec3(.75,.55,.37);
    float dim=length(vec2((q.x-sunpos)*.68,d));
    c+=sunpower*.4*vec3(1.,.76,.62)*exp(-10.*dim);
    return min(c,1.12);
}
