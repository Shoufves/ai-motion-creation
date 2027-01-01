#version 330
//sky05
uniform vec4 ride,cam,wave;
uniform int layer;
in vec3 world;
in vec3 local;
flat in vec3 seed;
out vec4 color;
void main(){
    vec2 p=local.xy;
    vec2 tc=p*vec2(1.61,.72)+seed.yz;
    vec4 a=texture(filament,tc*.73),b=texture(paint,tc);
    vec4 h=texture(foil,tc*vec2(1.62,2.77)+.018*(a.bg-.54));
    float edge=p.y+.087*(b.g-.46)+.087*(h.a-.41);
    if(edge<.05||edge>.94)discard;
    vec3 n=normalize(cross(dFdx(world),dFdy(world)));
    float spec=abs(dot(n,normalize(vec3(-.18,.67,.48))));
    float grain=.41*b.b+.43*a.r+.16*h.a+.24*h.r+.32*spec-.26;
    float l=.14*sin(p.x*5.6+seed.z)+.37+.138*(a.b-.5)+.049*(h.r-.5);
    float ridge=abs(edge-l);
    float pulse=ss(24.,3.,local.z);
    float j=mod(floor(ride.z+.28),3.);
    vec3 mid=seed.x<.24?rose:seed.y<.49?leaf:azure;
    vec3 c=lith(grain,ink,blue,mid,ice);
    if(layer==0){
        float glaze=abs(edge-.17-.12*b.g-.073*h.a);
        c=mix(c,mix(ink,blue,b.b),ss(.28,.59,edge)*.71);
        if(edge>l+.121)c=mix(c,orchid(.84*grain),.23);
        c=mix(c,mix(mid,ice,h.b),ss(.116,.014,ridge)*.94);
        c=mix(c,mix(ice,leaf,a.r),ss(.039,.008,glaze)*.86);
        if(p.y<.156&&j==0.)c=mix(ice,mid,.36*b.r);
        c=mix(c,ice,ss(.116,.055,edge));
        float iridescence=ss(.71,.91,grain+.11*h.b+.18*pulse);
        c+=vec3(.24,.28,.36)*iridescence;
    }else if(layer==1){
        c=mix(c,ice,ss(.116,.04,ridge)*.68);
        c=mix(c,mid,.32);
        c=mix(c,ice,ss(.33,.14,edge));
    }else c=mix(mid,ice,ss(.33,.78,grain+.18*h.b));
    c=mix(c,ice,ss(27.,78.,local.z)*(.41+.49*wave.z));
    color=vec4(c,1.);
}
