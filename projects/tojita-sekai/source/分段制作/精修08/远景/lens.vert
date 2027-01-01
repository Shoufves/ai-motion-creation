#version 330
uniform float f;
in vec3 xyz, axis, style;
out vec3 pos, norm, coord;
out float depth;
const float pi=3.14159265;
float e(float a,float b){return smoothstep(a,b,f);}
mat2 turn(float a){float c=cos(a),s=sin(a); return mat2(c,s,-s,c);}
void main(){
 // CAMERA
 vec3 rel=xyz-cam;
 depth=dot(rel,Z);
 vec2 at=origin*depth + turn(-roll)*vec2(dot(rel,X),dot(rel,Y))*focal;
 gl_Position=vec4(at/vec2(800.,450.)-depth,depth-.14,depth);
 pos=xyz; norm=axis; coord=style;
}
