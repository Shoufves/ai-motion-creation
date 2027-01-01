#version 330
uniform float t;
in vec4 st;
flat in float family;
out vec4 color;
void main(){
    float u=st.x,v=st.y;
    float a=clamp(fwidth(v),.012,.91);
    float g=mod(family,12.), i=floor(family/12.);
    float edge=sign(sin(1.1*g+1.3*i));
    float thickness=mix(2.7,.82,smoothstep(.11,.98,u));
    float rim=(abs(v-.78*edge)*st.w);
    float line=1.-smoothstep(.12,thickness+.83,rim);
    float engraving=1.-smoothstep(.08*a,1.33*a+.011,abs(v+.52*edge-.23*sin(g+u*4.)));
    float body=1.-smoothstep(1.-a,1.,abs(v));
    float lo=smoothstep(8143.+g,8186.+.6*g,t);
    float shine=.77+.23*sin(5.*u+1.6*g+t*.086);
    float ink=(1.-.4*i)*.96;
    float tip=mix(smoothstep(.0,.060,u),1.,smoothstep(8248.,8251.,t))*(1.-smoothstep(.91,1.,u));
    float lit=mix(1.,.42,smoothstep(.5,2.,i))*(.89+.11*cos(6.4*u+g));
    lit*=.93+.22*sin(11.*u-g*.4);
    float filament=max(line,.47*engraving*step(i,.5))*(.87+.13*shine)*lit;
    float alpha=body*lo*tip*max(ink,(1.25-.24*i)*filament);
    vec3 lapis=vec3(.015,.081,.212)+vec3(.118,.211,.282)*(.5+.5*edge*v);
    vec3 tint=mix(vec3(.29,.78,1.),vec3(.994,.995,.98),shine);
    alpha=clamp(alpha,0.,1.);
    color=vec4(mix(lapis,tint,filament)*alpha,alpha);
}
