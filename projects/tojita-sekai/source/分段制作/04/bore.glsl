uniform float f;
uniform int part,edition;
uniform vec4 lens,orient,wake,glide;
uniform sampler2D foil;
const float PI=3.14159265;
float clamp1(float a){return clamp(a,0.,1.);}
float S(float a,float b,float t){float k=clamp1((t-a)/(b-a));return k*k*(3.-2.*k);}
float square(float k){return k*k;}
float hash(float i){return fract(sin(i*72.31+37.2)*1143.917);}
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec4 project(vec3 w){
    float p=radians(lens.y),theta=radians(lens.z),r=radians(lens.w);
    vec2 side=turn(-theta)*w.xz;
    vec2 lift=turn(p)*vec2(w.y,side.y);
    float depth=lens.x-lift.y;
    vec2 screen=turn(r)*vec2(side.x,lift.x)*orient.x+orient.yz*depth;
    float near=.029;
    return vec4(screen.x*.5625,screen.y,(depth*(540.+near)-1080.*near)/(540.-near),depth);
}
