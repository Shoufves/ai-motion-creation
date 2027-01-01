#version 330
//common
in vec3 W;
in vec4 D;
in float sheen;
in vec3 normal;
uniform vec4 form,tune;
out vec4 color;
void main(){
    float r=form.x,side=form.y;
    float u=D.x,v=D.y;
    vec3 d=normalize(W-place.xyz);
    vec3 n=normalize(normal);
    vec3 g=reflect(d,n);
    vec2 coord=vec2(.51+.47*g.x,.48-.45*g.y);
    vec4 A=texture(foil,vec2(.63*u+.26*r-.121*tune.x,.28*v+.03*sheen));
    vec4 B=texture(foil,vec2(1.84*u+.31*r-.126*tune.x,1.32*v+.12*u));
    if(slab==4){
        float y=sin(v*6.283185);
        vec3 c=mix(steel,white,ramp(-1.,-.29,y));
        if(y>.53-.13*u)c=mix(night,sky,.46*B.r);
        if(y>.79)c=ink;
        if(u>.09+.13*y&&u<.21+.13*y&&y>.14)c=rose;
        if(y>.92||abs(y-.33+.14*u)<.047)c=white;
        color=vec4(c,1.);return;
    }
    vec3 sky0=texture(bay,coord).rgb;
    float cloud=texture(litho,coord).r;
    float cut=texture(city,coord).r;
    float q=g.y+.19*g.z+.087*cloud+.19*D.w+.07*B.a;
    float film=.41*A.r+.63*B.g+.08*B.a;
    vec3 water=mix(night,ink,ramp(-.61,.089,q));
    water=mix(water,sky,ramp(-.043,.31,q));
    water=mix(water,pearl,ramp(.37,.52,q));
    water=mix(water,night,ramp(.52,.61,q));
    water=mix(water,cold,ramp(.66,.82,q));
    water=mix(water,white,ramp(.84,.912,q));
    if(abs(q+.113)<.043)water=white;
    if(abs(q-.551)<.026)water=mint;
    if(side<0.&&q<-.47)water=mix(berry,rose,ramp(.36,.77,cut));
    vec3 surface=mix(mix(ink,sky,cloud),sky0,.48);
    float wear=A.g*.53+B.r*.31+.27*A.a;
    float strength=clamp(.35+v*.52+.13*A.b,0.,1.);
    vec3 c=mix(surface,water,strength);
    if(slab==0){
        float rim=v+.28*D.w+.059*B.r;
        c=mix(mix(deep,sky,wear),c,ramp(.02,.759,rim));
        if(side<0.)c=mix(c,mix(ink,mint,B.r),.53*(1.-ramp(.43,.92,rim)));
        if(rim>.89)c=mix(water,white,.054+.43*B.g);
        if(rim>.98)c=mix(white,mint,.25*B.g);
        if(v<.09+.044*A.a&&film<.54)discard;
        if(v>.71&&B.r<.15&&wear<.379)discard;
        vec4 bark=texture(foil,W.xy*vec2(.17,.24)+W.z*.176);
        c=mix(c,mix(steel,ink,bark.r),.46*ramp(.86,.45,v)*ramp(.27,.84,bark.g));
        if(rim<.93&&bark.b>.73)c=mix(c,pearl,.63*B.g);
    }else if(slab==1){
        float bit=film+.34*B.b+.38*D.w;
        if(bit<.72+.46*(1.-v))discard;
        c=mix(mint,white,ramp(.6,1.,bit));
    }else if(slab==2){
        if(v<.11||v>.91)c=white;
        if(v>.157&&v<.235)c=night;
        if(mod(r,3.)<.4&&v>.28&&v<.77)c=mix(berry,rose,cut);
        if(v>.33&&A.a<.15)discard;
    }else{
        c=mod(r,3.)<.65?mint:white;
        if(u<.27)c=sky;
    }
    float l=dot(c,vec3(.24,.64,.12));
    if(phase==1){
        c=mix(night,ink,ramp(.07,.32,l));
        c=mix(c,side<.0?rose:mint,ramp(.39,.47,l));
        if(l>.71)c=white;
    }else if(phase==2){
        c=mix(night,sky,ramp(.23,.39,l));if(l>.52)c=white;
        if(slab==1)c=rose;
    }else if(phase==3){
        c=mix(steel,white,ramp(.38,.85,l));
        if(l<.17)c=ink;
        if(l>.42&&l<.52)c=night;
        if(slab==2&&mod(r,3.)<.4)c=rose;
    }
    if(slab==3){
        if(length(W-place.xyz)<3. || W.y<.18)discard;
        if(phase>1)c=ink;
    }
    c=mix(c,pearl,.58*ramp(15.,57.,distance(place.xyz,W)));
    color=vec4(c,1.);
}
