#version 330
uniform sampler2D knots;
uniform float t;
out vec4 st;
flat out float family;
vec4 strand(int i){
    return texelFetch(knots,ivec2(clamp(i,0,136),gl_InstanceID),0);
}
void main(){
    int j=gl_VertexID%6;
    int i=gl_VertexID/6+(j==2||j==4||j==5?1:0);
    float side=j==1||j==3||j==5?1.:-1.;
    vec4 p=strand(i);
    vec2 delta=strand(i+1).xy-strand(i-1).xy;
    vec2 n=vec2(delta.y,-delta.x)/max(length(delta),.001);
    family=float(gl_InstanceID);
    st=vec4(float(i)/136.,side,p.w,p.z);
    gl_Position=vec4((p.xy+side*n*p.z)*vec2(1./960.,1./540.),0.,1.);
}
