#version 330
in vec3 ribbonUV;
flat in float group;
out vec4 color;
uniform float t;
void main(){
    float v=ribbonUV.y;
    float u=ribbonUV.x;
    float rim=max(.018,.64*fwidth(v));
    float strand=1.-smoothstep(rim,2.46*rim,1.-abs(v));
    float part=sin(group*4.12);
    float inside=1.-smoothstep(.0,rim*1.36,abs(v-.42*part-.29*cos(3.12*u+group)));
    float beat=smoothstep(8220.,8246.,t);
    float light=.61+.37*sin(group*4.+u*4.-.086*t);
    float gain=max(strand*(.64+.28*light),inside*.74)*(1.-smoothstep(.72,.99,u));
    float coated=smoothstep(8145.,8181.,t);
    vec3 edge=mix(vec3(.46,.88,1.),vec3(1.,.943,.937),light);
    vec3 enamel=mix(vec3(.018,.084,.24),vec3(.064,.33,.704),.41+part*.44);
    float wash=(.18+.1*light)*coated+.37*beat;
    if(group>=44.){
        float hairline=(1.-smoothstep(.0,1.6*rim,abs(v+.73+.14*sin(2.6*u+group))))*.54;
        float backlight=pow(max(0.,1.-abs(v+.57-.3*cos(u*3.24))),4.);
        gain=max(gain*.94,hairline+.19*backlight);
        enamel=mix(vec3(.018,.062,.218),vec3(.26,.72,.947),(.087+.32*light)*backlight+.084*part);
        wash=.84;
    }
    float alpha=max(gain,wash)*ribbonUV.z*smoothstep(.0,.17,u);
    color=vec4(mix(enamel,edge,gain)*alpha,alpha);
}
