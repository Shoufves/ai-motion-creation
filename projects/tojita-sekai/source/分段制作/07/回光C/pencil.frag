#version 330
uniform float t;
in vec4 st;
flat in float family;
out vec4 color;
void main(){
    float u=st.x;
    float d=abs(st.y)*(st.w+1.22);
    float fade=1.-smoothstep(st.w-.95,st.w+.95,d);
    float a=fade*st.z*(.88+.12*sin(u*3.1+family*2.));
    color=vec4(a*smoothstep(8167.,8194.,t));
}
