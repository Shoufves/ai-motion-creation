#version 330
//common
uniform vec4 shift,thrust,pulse;
uniform sampler2D city2;
in vec2 pos;
out vec4 color;
float hatch(vec2 st,float k){
    vec2 f=fract(st*vec2(135.,83.)+vec2(0.,floor(135.*st.x)*.5))-.5;
    return ramp(k+.034,k-.034,length(f));
}
void main(){
    vec2 sp=rot(-shift.w)*(pos-shift.xy);
    vec2 p=sp/shift.z;
    float t=thrust.x;
    float kick=thrust.y;
    float throw0=thrust.z;
    float push=thrust.w;
    float x=p.x;
    float side=sign(p.y);
    float y=abs(p.y);
    vec2 high=vec2(.49,.58)+pos*vec2(.236,-.331);
    vec4 chalk=texture(foil,vec2(.36*x-.61*t,.23*p.y+.26*t));
    vec4 oil=texture(foil,vec2(.09*x-.13*t,.62*p.y+.29*side+.039*chalk.a));
    vec4 torn=texture(foil,vec2(.57*x-.91*t,.31*p.y+.021*oil.a));
    float salt=.31*oil.a+.42*chalk.r+.36*torn.b;
    float thread=texture(litho,high+.047*vec2(-t,.04)).r;
    vec2 island=rot(-19.)*(pos*.24)+vec2(.57-.19*t,.26+.17*side);
    float shell=texture(city,vec2(.54+.16*pos.x-.084*t,.43-.22*pos.y)).r;
    vec3 c=mix(night,ink,.58*ramp(.32,.67,salt));
    if(phase==1)c=mix(white,pearl,thread);
    if(phase==2)c=mix(ink,sky,ramp(.22,.76,thread));
    if(phase==3)c=mix(berry,rose,ramp(.06,.71,thread));
    if(phase==4)c=mix(white,mint,ramp(.53,.84,thread));
    // As the two pressure lines diverge, each coast exposes a different impression of the sea floor.
    float q=max(.0,x);
    float warp=sin(x*2.03-1.82*t+side*.32);
    float lip=(.21+kick*(.39+.22*side)+.135*warp)*q+.039*sqrt(q);
    float corner=throw0*(.42+.32*side)*ramp(-.14,.73,q);
    float curve=lip+corner+.07*q*(chalk.b-.5);
    float crest=curve+(.17*salt+.27*oil.a+.086*torn.r-.133)*ramp(.02,.61,q);
    float d=y-crest;
    float D=y-curve;
    vec3 pigment=side>.0?rose:mint;
    if(phase==1||phase==3)pigment=side>.0?sky:rose;
    if(phase==2)pigment=side>.0?white:mint;
    if(phase==4)pigment=side>.0?ink:sky;
    vec2 coast=vec2(.5+.14*(pos.x-.71*t),.54-.44*side*pos.y);
    vec4 buildings=texture(art,coast);
    float piers=shell+.38*oil.a+.1*chalk.a;
    float arc=.3*x-.42-.31*warp;
    float channel=abs(D-.58-arc);
    if(channel<.21+.31*salt){
        float coverage=ramp(.23,.54,piers);
        vec3 water=phase==1?ink:mix(ink,sky,ramp(.47,.77,piers));
        c=mix(c,mix(water,pigment,hatch(pos+.12*t,.42*coverage)),coverage);
    }
    if(channel<.13+.029*salt)c=mix(ink,white,ramp(.34,.52,shell));
    if(buildings.a>.212&&D>.12&&x>-.82+.44*D)c=mix(night,pigment,ramp(.21,.72,buildings.r));
    if(d<.07*q&&x>0.){
        c=mix(ink,pigment,ramp(.42,.77,salt));
        if(d>-.04*q)c=phase==1?night:white;
    }
    float incision=y/(.01+curve);
    if(incision<.86&&x>0.){
        c=mix(night,ink,ramp(.11,.69,salt));
        if(incision<.654)c=pigment;
        if(incision<.541)c=night;
        if(incision<.48){
            vec2 pick=vec2(.46+.16*pos.x+.038*side-.041*t,.61-.34*pos.y);
            float l=texture(city2,pick).r;
            float tonal=.72*l+.31*salt;
            c=mix(ink,white,ramp(.29,.76,tonal));
            if(phase>1)c=mix(mix(berry,rose,ramp(.42,.56,tonal)),white,ramp(.57,.74,tonal));
            if(phase==3)c=mix(white,mint,ramp(.44,.73,tonal));
            if(incision>.46)c=white;
        }
        if(abs(incision-.79)<.017)c=white;
    }
    // The gouge is measured in the travelling woodcut until it becomes the next wave.
    float lift=ramp(5285.,5298.8,f);
    float sail=ramp(5290.,5299.,f);
    float atip=ramp(.018,.6,q);
    float run=pos.x-.29*t;
    vec4 blade=textureLod(foil,vec2(.39*run,1.25*p.y+.03*oil.a),2.6);
    vec4 dry=texture(foil,vec2(.81*run-.39*t,2.38*p.y+.027*blade.r));
    float shiver=.033*sin(5.74*run-t)+.012*sin(14.7*run+3.3*t);
    float curl=.92*sin(1.26*pos.x+.561)-.104;
    float spine=mix(p.y*shift.z,curl*-1.+pos.y,lift*atip);
    float wake=atip*(.024+.018*q+.09*sail);
    float wear=.36*oil.r+.52*blade.g+.52*dry.b;
    float broken=spine-atip*(shiver+.038*(blade.r-.41)+.014*dry.a);
    float feather=broken<0.?.77+.32*sin(6.11*run-.41):1.+.28*cos(3.8*run);
    float width=(.012+wake*feather+.012*push)*(.75+.32*wear);
    float seam=(abs(broken)-width)/shift.z;
    if(x>.0){
        float n=broken/width;
        float lip=n+.13*dry.a;
        vec3 edge=broken>0.?ink:night;
        if(lip<-.91)edge=sky;
        if(abs(lip)<.82)edge=mix(ink,sky,ramp(.42,.76,wear));
        if(abs(lip-.34)<.37&&wear>.36)edge=broken<0.?mint:white;
        if(abs(lip+.34)<.08)edge=white;
        if(abs(lip-.17)<.13&&wear>.68)edge=pearl;
        if(abs(n)<.21+.21*blade.b)edge=mix(rose,white,ramp(.86,1.04,wear));
        if(abs(n+.11)<.055)edge=white;
        if(n<-.29&&blade.b>.54)edge=mint;
        if(abs(n)<1.26) c=edge;
        if(wear>.76&&abs(n)<1.67&&abs(n)>1.17)c=broken>0.?sky:mint;
        if(wear>.91&&abs(n)<1.82&&abs(n)>.57)c=white;
    }
    // Brief bites expose different parts of the carved print instead of flashing the whole screen.
    float strike=pos.x+.76*pulse.x*pos.y+.17*pos.y*pos.y;
    float sliver=abs(strike-pulse.y);
    float cutback=sliver-.49*pulse.z-.044*salt+.34*sp.y*sp.y-.052*sin(9.*sp.y+3.*t);
    if(f<5280.&&cutback<.0&&pulse.z>.0){
        float l=dot(c,vec3(.2,.62,.18));
        c=mix(mix(white,mint,hatch(rot(18.)*pos,.49*salt)),night,ramp(.27,.52,l));
        if(l>.705)c=sky;
        if(cutback>-.028)c=rose;
    }
    // The two return strokes carry a negative print of the coast under the centre seam.
    if(f>=5280.&&pulse.z>.0){
        float reverse=pulse.x;
        float along=.5+.334*pos.y*reverse;
        float across=pos.x+.79*reverse*pos.y+.093*pos.y*pos.y-pulse.y;
        float scale=mix(.078,.136,along)*(.82+pulse.z);
        if(reverse>.0)scale*=1.24;
        float w=(across+.013*(salt-.5))/scale;
        float uvx=.48-.51*along+.027*pulse.y;
        if(reverse>.0)uvx=.83-.6*along-.035*pulse.y;
        vec4 coastInk=texture(art,vec2(uvx,clamp(.97+.313*w,.01,.99)));
        float coverage=ramp(.09,.68,coastInk.a)*ramp(-2.51,-2.31,w);
        float boundary=.29+.052*(chalk.b-.45);
        float aa=max(.001,fwidth(w));
        float core=ramp(-.28-aa,-.28,w);
        float mask=max(core,coverage)*ramp(boundary+aa,boundary,w);
        float bright=ramp(.22,.67,dot(c,vec3(.2,.62,.18)));
        float relief=ramp(.27,.72,coastInk.r+.18*(salt-.6));
        vec3 etch=mix(ink,cold,relief);
        vec3 emboss=mix(mint,white,relief);
        vec3 cut=mix(emboss,etch,bright);
        if(w>-.09)cut=mix(white,deep,bright);
        if(w>.18)cut=reverse<0.?rose:mint;
        float under=x>.0?ramp(.033,.036,seam):1.;
        c=mix(c,cut,mask*under);
    }
    color=vec4(c,1.);
}
