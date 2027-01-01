uniform float f;
uniform int mode;
uniform vec4 clock,aim;
uniform sampler2D foil,cloud,cuttings,marble;
const vec3 midnight=vec3(.018,.025,.17), ink=vec3(.023,.081,.36);
const vec3 cobalt=vec3(.026,.235,.965), silk=vec3(.665,.836,1.);
const vec3 mint=vec3(.126,.987,.864), jade=vec3(.018,.604,.736);
const vec3 poppy=vec3(1.,.096,.424), cherry=vec3(1.,.596,.759), ice=vec3(.99,1.,.972);
const float TAU=6.2831853;
mat2 spin(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float sat(float x){return clamp(x,0.,1.);}
float noise1(float d){
    vec3 p=fract(vec3(d)*vec3(.1031,.11369,.13787));
    p+=dot(p,p.yzx+19.19);
    return fract((p.x+p.y)*p.z);
}
float wave(float u){return .5+.5*sin(u);}
float dash(vec2 v){
    vec2 c=abs(v);
    return sqrt(c.x)+sqrt(c.y);
}
