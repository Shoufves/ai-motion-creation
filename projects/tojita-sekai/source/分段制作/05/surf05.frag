#version 330
//sky05
in vec3 flow;
in vec4 web;
uniform int job,paper;
uniform float side;
out vec4 color;
void main(){
    if(job!=0){
        if(job==2&&flow.x>.69)discard;
        color=vec4(flow.z<.08?leaf:flow.z>.986?rose:ice,1.);return;
    }
    vec2 tc=vec2(flow.z*.081+.019*flow.x,.085*flow.x+.036*flow.y);
    vec4 s=texture(foil,tc),l=texture(paint,tc*.59),b=texture(foil,tc*3.+.067*l.gb);
    float sea=.47*l.r+.36*s.r+.16*b.b+.088*b.a;
    float pen=web.y+.32*(s.b-.5)+.49*(l.a-.5)+.22*(b.r-.5);
    vec3 c=glacier(.75*sea+.06);
    vec3 n=normalize(cross(dFdx(flow),dFdy(flow)));
    float relief=abs(n.y);
    float shade=pen*.74+.18*s.r+.17*relief-.21;
    vec3 cliff=mix(glacier(shade),beryl(shade),ss(.5,.94,pen));
    c=mix(c,cliff,ss(.097,.28,web.x));
    c+=.13*(s.a-.45);
    c=mix(c,pale,.51*ss(.58,.84,sea));
    c=mix(c,ice,ss(.72,.91,sea)*ss(.08,.0,web.x));
    c=mix(c,ice,ss(.963,1.133,pen+.17*b.a));
    c=mix(c,mix(pale,ice,sea),.67*ss(6.,27.,1./gl_FragCoord.w));
    if(paper==1){
        c=mix(mix(blue,ink,ss(.12,.34,web.x)),side<0.?rose:leaf,ss(.33,.46,pen));
        c=mix(c,ice,ss(.86,.93,pen));
    }
    color=vec4(c,1.);
}
