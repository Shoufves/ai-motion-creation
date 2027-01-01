#version 330
uniform float f;
in vec3 position;
in vec2 uv;
in vec4 phase;
in vec3 basis;
out vec2 local;
out vec3 intercept;
flat out vec4 paint;
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
    float hit=phase.x;
    float angle=phase.y;
    float kind=phase.z;
    float seed=phase.w;
    float pr=fract(seed)*22.67;
    float cycle=floor(seed);
    float delta=f-hit;
    float kick=step(9829.,f);
    float rise=clamp((f-9828.)*.25,0.,1.);
    float wind=basis.y;
    float age=.12*delta*wind;
    float life=clamp(1.+age*.56,0.,1.);
    float z=.96-age;
    float radius=basis.x*(.38+.68*life)*(.19+.81*rise);
    float sweep=angle+.32*sin(.84*cycle)*life+.15*(1.-life);
    vec3 p=position;
    p.yz=turn(.68*sin(seed*44.)+age*(.51+pr*.081))*p.yz;
    p.xz=turn(.32*sin(2.7*pr)+.41*age)*p.xz;
    p.xy=turn(1.01*cos(seed*41.)+.37*age)*p.xy;
    p*=.18+.82*life;
    p.y-=radius;
    p.xy=turn(sweep)*p.xy;
    p.z+=z;
    vec2 focus=vec2(.0667,-.0917)+vec2(-.16,.08)*smoothstep(9829.,9856.,f);
    focus+=vec2(.24,.12)*smoothstep(9858.,9877.,f)-vec2(.55,.40)*smoothstep(9882.,9901.,f);
    p.xy+=focus*p.z;
    if(cycle>4.9)p.y+=.058*life;
    gl_Position=vec4(p.xy*vec2(1.125,2.),p.z-.09,p.z);
    local=uv;
    intercept=vec3(position.xy,p.z);
    paint=vec4(kind,seed,basis.z,smoothstep(.0,.45,life)*kick);
}
