#version 330
in vec3 ribbonUV;
flat in float group;
out vec4 color;
uniform float t;
void main(){
    float u=ribbonUV.x, k=ribbonUV.y;
    float edge=clamp(fwidth(k),.017,.48);
    float taper=1.-smoothstep(.67,1.,u);
    float stage=smoothstep(8224.,8245.,t);
    float paper=1.-smoothstep(1.-edge,1.,abs(k));
    float glint=.58+.33*sin(group*1.29+u*6.-.082*t);
    float flank=sign(sin(group+1.));
    float fine=1.-smoothstep(edge*.27,edge*1.96,abs(k+.81*flank));
    float fibre=1.-smoothstep(edge*.13,edge*1.38,abs(k-.24*sin(group+u*4.76)-.39*flank));
    float rim=pow(max(0.,1.-abs(k+.54*flank)),2.6);
    vec3 night=vec3(.02,.074,.23);
    vec3 cobalt=vec3(.063,.34,.681);
    vec3 ink=mix(night,cobalt,.083+.51*rim*glint+.12*glint);
    vec3 sky=mix(vec3(.174,.724,1.),vec3(1.,.955,.952),glint);
    float weight=(.21+.22*stage+.106*glint);
    if(group>=44.)weight=.66+.14*glint;
    if(group>=24.&&group<44.)weight=.13+.19*glint;
    float detail=max(fine*.83,fibre*.51)*taper*(.35+.76*glint);
    float join=smoothstep(.0,mix(.14,.048,stage),u);
    detail*=mix(1.,smoothstep(.0,.154,u),stage);
    float cover=paper*ribbonUV.z*join*(1.-smoothstep(.84,1.,u))*max(weight,detail);
    color=vec4(mix(ink,sky,detail+.17*rim*glint)*cover,cover);
}
