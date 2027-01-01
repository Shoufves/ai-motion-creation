in vec2 st;
uniform vec3 loc,bx,by,bz,last;
uniform float side;
out vec2 uv;
out vec3 wet;
out vec3 source;
void main(){
    uv=st;
    vec3 v=foldPoint(st.x,side,st.y,wet);
    source=v*24.+last;
    vec3 rel=source-loc;
    float z=dot(bz,rel);
    gl_Position=vec4(1.02375*dot(bx,rel),1.82*dot(by,rel),z-.11,z);
}
