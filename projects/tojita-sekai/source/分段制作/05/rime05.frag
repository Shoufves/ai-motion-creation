#version 330
//sky05
uniform vec4 ride;
in vec3 local,wp;
flat in vec3 colorID;
out vec4 color;
void main(){
    float ch=fract(local.y*6.);
    vec3 n=normalize(cross(dFdx(wp),dFdy(wp)));
    float spec=abs(dot(n,vec3(.59,.28,.755)));
    vec2 tc=local.xy*vec2(.72,1.6)+colorID.xy;
    vec4 a=texture(foil,tc);
    vec4 b=texture(paint,tc*1.91+.13);
    float x=.91*spec+.17*(a.b-.45)+.17*(b.a-.46)+.06*a.r;
    vec3 c=glacier(x);
    if(colorID.x>.69)c=beryl(x);
    if(colorID.z<.122)c=orchid(x);
    float edge=ss(.048,.005,min(ch,1.-ch));
    c=mix(c,ice,edge*.89+.09*ss(.96,.76,local.z));
    if(spec<.23)c=mix(c,blue,.28);
    if(local.x<.17)c=mix(c,ice,ss(.14,.0,local.x));
    c=mix(c,vec3(.13,.49,.958),ss(21.,64.,wp.z)*.79);
    color=vec4(c,1.);
}
