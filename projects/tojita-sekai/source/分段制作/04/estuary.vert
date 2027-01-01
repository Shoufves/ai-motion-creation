#version 330
//common
layout(location=0)in vec2 st;
out vec3 world;
out vec2 screenPos;
out vec4 relief,zone;
void main(){
    float m=(st.x-.5)*2.;
    float x=action.z+183.*m+363.*m*m*m;
    float w=st.y;
    float lat=6.2+137.*w+351.*pow(w,7.);
    float r=riseAlong(x,side);
    float edge=sin(.29*x-.11*lat+.18*tip.z);
    float ripple=.69*edge+.41*sin(x*.48+lat*.89);
    float height=-.57-.48*ramp(24.,43.,lat)-ramp(28.,89.,lat)*1.73;
    vec3 p=vec3(x,height,lat*side);
    world=edged(p);
    relief=vec4(x,lat,r,side);
    zone=vec4(p,edge);
    gl_Position=project(world);
    gl_Position.z=gl_Position.w-.29;
    screenPos=gl_Position.xy/max(.001,gl_Position.w);
}
