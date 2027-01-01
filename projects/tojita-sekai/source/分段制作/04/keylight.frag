#version 330
uniform float f;
uniform int stepNo;
uniform sampler2D snapshot,cloud,grain,key;
in vec2 uv;
out vec4 color;
const vec3 blue=vec3(.028,.185,.748);
const vec3 white=vec3(.953,1.,1.);
const vec3 navy=vec3(.009,.062,.23);
const vec3 jade=vec3(.012,.908,.783);
const vec3 pink=vec3(1.,.209,.548);
void main(){
    float n=float(stepNo);
    float r=f-4335.-n*3.;
    vec2 q=(uv-.5)*vec2(3.555556,2.);
    float a=radians(-12.-n*6.6-r*1.85);
    float t=(f-4335.);
    vec2 pivot=vec2(-.76+.077*n*n+.076*r,.21-.061*n-.043*r);
    vec2 local=mat2(cos(a),-sin(a),sin(a),cos(a))*(q-pivot);
    vec3 print=texture(snapshot,uv).rgb;
    float u=local.x;
    float v=local.y+.02*u*u;
    vec4 wash=texture(grain,vec2(u*.096-t*.061,v*1.1+.042*u));
    vec4 steam=texture(cloud,vec2(.37-.061*u+.027*t,.52+v*.49));
    float k=dot(print,vec3(.24,.49,.27));
    float slit=v+.008*(wash.y-.32);
    float amount=.035+.046*n+.031*r;
    vec3 reflected=mix(mix(blue,jade,steam.r),white,smoothstep(.58,.81,steam.r));
    if(n>=1&&print.r<.67&&k<.53&&print.g>print.r) print=mix(navy,reflected,smoothstep(.33,.61,.64*steam.a+.46*wash.g));
    if(n>=2){
        print=mix(navy,blue,smoothstep(.24,.36,k));
        if(k>.636+.06*wash.a)print=white;
        if(k>.44&&k<.53)print=jade;
        if(texture(snapshot,uv).r>texture(snapshot,uv).g+.16)print=pink;
    }
    if(slit>-.49&&slit<.39&&u>-.6&&wash.g>.775)print=mix(print,white,.81);
    if(n>=2&&abs(slit-.21*u)<.019+.051*(n-2.))print=jade;
    if(n>=3&&abs(slit-.24*u)<.051+.032*(n-3.))print=navy;
    if(n==4){
        float cut=slit-(u+.34)*.76;
        if(cut>.126)print=vec3(.041,.21,.71)+wash.g*.15;
        if(cut>.0&&cut<.18)print=white;
        if(cut<.0&&cut>-.13)print=pink;
        if(cut<-.45&&slit<-.19)print=navy;
    }
    color=vec4(print,1.);
}
