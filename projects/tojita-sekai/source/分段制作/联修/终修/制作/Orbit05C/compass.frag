#version 330
//ink
in vec2 plane;
out vec4 color;
void main(){
    float t=f<6211.?f-6176.:f-6247.;
    float e=mode==4?mod(t,13.2):t<8.?t:t<17.?t-8.:t<26.?t-17.:t-26.;
    float a=exp(-e*.23);
    float fade=mode==4?1.:1.-.68*smoothstep(6268.,6282.,f);
    float grow=.31+.17*a+.103*cos(t*.184+.24);
    vec2 size=vec2(grow,.69+.21*sin(t*.23+1.08)+.27*a);
    vec2 p=spin(.11*aim.z+.107*sin(t*.189-.94))*(plane-aim.xy);
    vec2 q=p/(size*fade);
    float d=dash(q);
    float grain=textureLod(foil,vec2(.47,.32)+q*.094-.007*clock.x,3.25).g;
    float axis=q.y;
    float line=abs(axis);
    float core=.687+.014*grain;
    float aa=clamp(fwidth(d)*.76,.001,.066);
    float ab=clamp(fwidth(line)*.7,.0004,.02);
    float border=core+.184+.017*grain;
    float a0=1.-min(smoothstep(border-aa,border+aa,d),smoothstep(.013-ab,.013+ab,line));
    float a1=1.-min(smoothstep(core+.12-aa,core+.12+aa,d),smoothstep(.009-ab,.009+ab,line));
    float a2=1.-min(smoothstep(core-aa,core+aa,d),smoothstep(.005-ab,.005+ab,line));
    vec3 ink0=mix(cobalt,mix(mint,silk,.49),a1);
    color=vec4(mix(ink0,ice,a2),a0);
}
