#version 330
//sky05
in vec3 local,vtx;
flat in vec3 seed;
out vec4 color;
void main(){
    vec3 n=normalize(cross(dFdx(vtx),dFdy(vtx)));
    vec3 l=normalize(vec3(-vtx.xy,3.21));
    float light=dot(n,l)*.5+.5;
    vec2 uv=local.xy*.41+local.z*.16+seed.xy;
    vec4 g=texture(paint,uv),h=texture(filament,uv*1.13);
    float p=.49*light+.25*g.g+.25*h.r+.14*h.a-.08;
    vec3 c=seed.x>.53?lith(p,ink,blue,leaf,ice):lith(p,ink,violet,rose,sun);
    c=mix(c,ice,ss(.22,.09,abs(n.z))*.71);
    c=mix(c,ink,ss(.45,.1,light)*.89);
    c+=vec3(.4,.42,.96)*ss(.57,.73,g.b)*ss(.31,.49,light);
    color=vec4(mix(c,vec3(.17,.18,.76),ss(19.,68.,1./gl_FragCoord.w)*.78),1.);
}
