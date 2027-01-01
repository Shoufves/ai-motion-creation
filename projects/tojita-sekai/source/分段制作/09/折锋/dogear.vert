in vec2 st;
uniform vec3 loc,bx,by,bz,last;
uniform float side;
out vec2 uv;
out vec3 stock,world0;
void main(){
    uv=st;
    vec3 pos=tip(st.x,side,st.y,stock);
    world0=pos;
    vec3 rel=last+24.*pos-loc;
    float depth=dot(bz,rel);
    gl_Position=vec4(1.02375*dot(bx,rel),1.82*dot(by,rel),depth-.11,depth);
}
