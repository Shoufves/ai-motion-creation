#version 330
//sky05
uniform int layer;
uniform sampler2D bolt;
in vec3 local,xyz;
flat in vec3 seed;
out vec4 color;
void main(){
    vec2 p=local.xy;
    vec4 a=texture(filament,p*vec2(.77,.44)+seed.xy);
    vec4 h=texture(foil,p.yx*vec2(.84,2.31));
    float x=abs(p.y-.5);
    float grain=.46*a.r+.31*h.g+.19*h.b+.17*a.b;
    if(x>.37+.19*grain)discard;
    vec3 n=normalize(cross(dFdx(xyz),dFdy(xyz)));
    float value=abs(dot(n,normalize(vec3(-xyz.xy,1.61))));
    float r=grain*.57+value*.41+local.z*.17-.1;
    vec3 c=lith(r,ink,vec3(.047,.072,.424),vec3(.301,.467,1.),ice);
    if(p.y<.5)c=lith(r,ink,vec3(.36,.033,.448),rose,sun);
    vec4 g=texture(bolt,vec2(p.y,1.-p.x));
    if(seed.y<.36&&p.y>.5)c=beryl(r);
    if(layer==0)c=mix(c,mix(rose,sun,g.r),g.a*.83);
    c=mix(c,mix(ice,sun,seed.z),ss(.39,.48,x-.062*h.a));
    if(layer==2)c=mix(ice,seed.x>.5?rose:leaf,seed.z);
    c=mix(c,vec3(.942,.257,.713),ss(27.,71.,1./gl_FragCoord.w)*.76);
    color=vec4(c,1.);
}
