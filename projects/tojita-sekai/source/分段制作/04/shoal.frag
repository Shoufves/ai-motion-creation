uniform sampler2D masonry,rim,quay;
uniform vec4 comb,crossing;
void main(){
    float sweep=detail.x;
    float a=detail.y;
    float side=detail.w;
    float h=normal.x,g=normal.y;
    float w=comb.w;
    vec3 D=normalize(W-place.xyz);
    vec3 air=skymap(D);
    float range=length(W-place.xyz)/w;
    vec4 scratch=texture(foil,vec2(sweep,a*1.27+.081*comb.z));
    vec4 dye=texture(foil,vec2(sweep*2.0-.037*comb.z,.63*a+.087*h));
    vec4 foam=texture(foil,vec2(sweep*3.,6.3*a+.11*scratch.g+.054*comb.z));
    float coast=.506+.199*sweep;
    float depth=texture(masonry,vec2(coast,.065+.68*a+.18*h)).r;
    float print0=texture(rim,vec2(.19*sweep+.47,.11+.74*a)).r;
    float chisel=.34*depth+.27*print0+.32*scratch.a+.25*dye.r;
    float past=a+.012*foam.r+.049*(scratch.b-.5);
    float intensity=.51*scratch.r+.25*foam.g+.44*dye.a;
    vec3 c;
    if(slab==1){
        float fault=past+.18*(g-.5)+.091*h;
        vec3 wash=mix(ink,sky,ramp(.11,.62,intensity));
        wash=mix(wash,cold,ramp(.54,.8,intensity));
        wash=mix(wash,pearl,ramp(.69,.82,intensity+.08*foam.r));
        vec3 underside=mix(ink,steel,ramp(.23,.54,chisel));
        underside=mix(underside,pearl,ramp(.48,.72,chisel));
        c=mix(wash,underside,ramp(.25,.63,past));
        vec3 glaze=mix(mint,mix(cold,rose,.69),side);
        float vein=fault-.51-.062*h-.03*scratch.b;
        if(vein>.0&&vein<.24)c=mix(ink,glaze,ramp(.21,.8,chisel+.05*dye.b));
        if(vein>.11&&vein<.144)c=white;
        if(vein>.173&&vein<.23)c=mix(ink,white,dye.b);
        if(fault>.763)c=mix(sky,pearl,ramp(.19,.59,intensity));
        if(past>.915-.041*g)c=mix(white,mint,.46*dye.r);
        if(past>.96+.03*foam.r&&scratch.r<.53)discard;
        c=mix(c,white,.77*ramp(.63,.81,intensity+.13*scratch.a));
    }else{
        vec4 obj=texture(quay,vec2(coast,.98-detail.z*.97));
        float ends=ramp(.0,.05,min(coast,1.-coast));
        if(obj.a*ends<.56)discard;
        c=mix(steel,pearl,ramp(.09,.61,obj.r+.14*scratch.g));
        c=mix(c,white,.32*ramp(.16,.0,detail.z+.13*foam.a));
        if(obj.r>.64)c=white;
    }
    float l=dot(c,vec3(.25,.61,.14));
    if(phase==1)c=mix(mix(night,ink,ramp(.16,.53,l)),mint,ramp(.59,.93,l));
    if(phase==2)c=mix(berry,pearl,ramp(.18,.75,l));
    if(phase==3)c=mix(cold,white,ramp(.02,.68,l));
    vec3 base=air;
    if(D.y<-.0001)base=tide(place.xyz-D*place.y/D.y,D);
    float fog=.11+.36*ramp(37.,116.,range)+.22*(1.-normal.z);
    c=mix(base,mix(c,air,fog),ramp(.0,.19,a));
    float q=ramp(4624.,4632.,f);
    color=vec4(mix(c,ink,.93*q*q),1.);
}
