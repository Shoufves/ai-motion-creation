uniform sampler2D plate,grit;
uniform vec4 tip;
void main(){
    vec3 ray=normalize(world-place.xyz);
    float x=relief.x, v=relief.y, k=relief.w;
    float distance0=length(world-place.xyz);
    float p=tip.z;
    vec2 loc=vec2(.004*x+.17*k+.33,.008*v+.031*relief.z);
    vec4 dry=texture(foil,loc*vec2(5.3,3.7)+.043*p);
    vec4 lace=texture(foil,vec2(.043*x,.09*v+.004*x+.012*p));
    float under=texture(plate,loc).r;
    float slope=texture(city,vec2(loc.x,.78-loc.y)).r;
    float map0=texture(grit,vec2(loc.y,.41+.022*x)).r;
    float wash=.49*dry.r+.35*lace.g+.26*dry.b;
    float film=.38*slope+.21*map0+.35*under+.33*wash;
    float pull=ramp(-18.,37.,x-action.z);
    float distanceAlong=.017*v+.025*zone.w+.131*relief.z+.029*sin(.1*x+.18*p);
    float arc=distanceAlong-.068*film-.069*lace.r;
    vec3 highlight=k>.0?rose:mint;
    vec3 seabed=mix(ink,sky,ramp(.21,.69,wash));
    seabed=mix(seabed,cold,ramp(.46,.81,film));
    seabed=mix(seabed,pearl,ramp(.57,.88,film+.15*lace.g));
    vec3 ridge=mix(night,ink,ramp(.11,.53,film));
    ridge=mix(ridge,sky,ramp(.43,.72,wash));
    ridge=mix(ridge,white,ramp(.71,.91,wash));
    vec3 c=mix(seabed,ridge,ramp(.38,.86,arc));
    if(arc>.79)c=mix(c,mix(highlight,white,under),ramp(.48,.83,film+.12*pull));
    if(arc>.837&&arc<.899)c=white;
    if(arc>.97)c=mix(ink,white,ramp(.22,.55,film));
    if(arc>1.22)c=mix(night,sky,ramp(.46,.84,film));
    if(arc>1.48)c=mix(sky,white,ramp(.24,.81,film));
    vec3 atmosphere0=atmosphere(ray);
    float signedDistance=abs(v-34.-.28*(x-action.z))+.6*zone.w;
    if(phase>0){
        vec3 deepSea=phase==2?pearl:night;
        vec3 salt=phase==2?ink:sky;
        c=mix(deepSea,salt,ramp(.48,.79,film));
        if(abs(arc-1.04)<.087)c=mix(deepSea,highlight,ramp(.41,.65,wash));
        if(arc>1.29)c=mix(deepSea,salt,ramp(.62,.84,film));
        if(arc>1.496)c=mix(salt,white,ramp(.35,.57,film));
        if(abs(arc-.82)<.01&&film>.34)c=white;
        if(phase==3)c=mix(c,night,.33);
    }
    float haze=ramp(.72,1.71,distance0/(116.+137.*tip.w));
    if(ray.y<-.001)atmosphere0=mix(ocean(place.xyz-ray*place.y/ray.y,ray),atmosphere(vec3(ray.x,0.,ray.z)),ramp(.089,.004,-ray.y));
    float turn=ramp(13.,41.,v);
    c=mix(atmosphere0,c,turn*(1.-haze)*ramp(2.35,1.62,arc));
    color=vec4(c,1.);
}
