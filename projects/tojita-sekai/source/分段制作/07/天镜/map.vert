#version 330
in vec3 xyz;
void main(){
    vec3 c=xyz-vec3(924.,-280.,0.);
    gl_Position=vec4((c.xy+vec2(.781,-.461)*c.z)/1620.,-c.z/910.,1.);
}
