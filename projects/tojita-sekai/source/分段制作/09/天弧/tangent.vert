#version 330
in vec2 xy;
out vec2 uv;
out float zEye;
out float polarity;
uniform vec3 origin,u,v;
uniform vec4 twist;
uniform vec3 pos,viewX,viewY,viewZ;
uniform float curve;
void main(){
    uv=xy;
    vec2 ab=xy-.5;
    float reach=ab.x;
    float camber=curve*reach*reach+twist.w*reach*reach*reach;
    float k=twist.x*(reach+.21);
    float drop=ab.y*cos(k);
    vec3 z=normalize(cross(u,v));
    vec3 p=origin+u*ab.x+v*(camber+drop)+z*(length(v)*ab.y*sin(k)+twist.y*reach+twist.z*reach*reach);
    vec3 d=p-pos;
    vec3 guest=normalize(cross(normalize(u)+normalize(v)*(2.*curve*reach),normalize(v)*cos(k)+z*sin(k)));
    polarity=dot(guest,normalize(d));
    zEye=dot(d,viewZ);
    gl_Position=vec4(1.02375*dot(d,viewX),1.82*dot(d,viewY),zEye-.016,zEye);
}
