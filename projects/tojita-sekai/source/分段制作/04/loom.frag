#version 330
//common
in vec4 tag;
in vec3 world;
in vec3 local;
uniform vec4 block,wind;
out vec4 color;
void main(){
    vec3 p=world;
    if(p.y<.0)discard;
    p.y*=wind.z;
    float u=tag.x,v=tag.y,a=tag.z,number=tag.w;
    vec3 look=normalize(p-place.xyz);
    vec2 uv=local.xy+vec2(.11,.031);
    vec4 ash=texture(foil,uv*1.48);
    vec4 stain=texture(foil,vec2(.092*v+.063*a,u)+block.xy);
    float seen=texture(city,vec2(.21+local.x*.78,.86-.64*local.y)).r;
    float signal=texture(litho,uv*vec2(.722,-.57)+vec2(.153,.81)).r;
    float enameled=sin(3.*u+.32*block.x+.64*look.z+a*2.16+ash.a*.32);
    vec3 porcelain=mix(steel,pearl,ramp(-.81,.22,a+.23*ash.g));
    porcelain=mix(porcelain,white,ramp(.21,.64,a));
    porcelain=mix(porcelain,ink,.14*ash.g+.18*stain.a);
    float t=enameled+.14*stain.b;
    vec3 silver=mix(night,sky,ramp(-.87,-.35,t));
    if(t>-.42)silver=pearl;
    if(t>-.18)silver=ink;
    if(t>-.061)silver=mix(steel,white,ramp(.03,.59,t));
    if(t>.72)silver=night;
    if(abs(t-.32)<.07)silver=mint;
    vec3 c=porcelain;
    vec3 accent=block.z>20.?mix(ink,cold,.61):block.z<10.?steel:rose;
    if(slab==0){
        if(number==1.||number==2.||number==4.)c=silver;
        if(number==3.)c=mix(ink,night,stain.a);
        if(number==5.)c=mint;
        if(u>.181&&u<.214&&number<2.)c=accent;
        if(u>.786&&u<.818&&number!=2.)c=mix(accent,night,ramp(-.76,.55,-a));
        if(u>.86&&number<2.)c=mix(c,silver,.6);
        if(abs(u-.228)<.0028||abs(u-.825)<.0021)c=night;
        if(u<.12)c=mix(night,c,ramp(.0,.12,u));
    }else if(slab==1){
        c=mix(ink,white,ramp(.14,.71,a));
        if(mod(number,7.)==1.)c=accent;
    }else if(slab==2){
        float bend=sin(4.*u+2.*v+.12*f+number);
        float l=signal*.51+seen*.26+.11*bend+.25*stain.g;
        float open=wind.w;
        if((v>.87&&u>.24)||(u>.88-.25*stain.a&&v>.18))discard;
        c=mix(ink,sky,ramp(.12,.67,l));
        c=mix(c,pearl,ramp(.47,.54,l));
        if(number==2.||number==4.)c=mix(ink,accent,ramp(.15,.44,l));
        c=mix(c,mix(mint,white,ramp(.14,.71,seen)),ramp(.78,.92,l)*.81);
        if(v<.17)c=silver;
        if(v>.794)c=white;
        if(v>.661&&v<.684)c=night;
        if(l<.19&&number==1.)discard;
    }else if(slab==3){
        c=silver;
        if(u>.7)c=mix(ink,sky,ramp(-.21,.41,t));
        if(abs(u-.76)<.03||u>.96)c=white;
        if(u<.48)c=mix(mint,c,ramp(.34,.51,u+.07*stain.r));
    }else{
        if(wind.w<.036||stain.b+.3*ash.a<.56*v+.141)discard;
        c=mix(sky,mint,ramp(.26,.52,v+.18*stain.a));
        c=mix(c,white,ramp(.39,.85,v+.18*ash.r));
    }
    if(phase==1){
        float l=dot(c,vec3(.21,.67,.12));
        if(slab!=2)c=mix(night,sky,ramp(.36,.69,l));
        if(l>.66)c=white;
        if(slab==2&&wind.w>.51)c=stain.r>.52?mint:white;
    }else if(phase==2){
        float l=dot(c,vec3(.22,.65,.13));
        c=mix(night,white,ramp(.41,.5,l));
        if(slab==2)c=mix(rose,white,ramp(.34,.63,l));
        if(slab==4)c=mix(mint,white,ramp(.26,.78,v+.26*stain.a));
        if(slab==1)c=night;
        if(slab==2&&f>=5123.){
            c=mix(ink,sky,ramp(.21,.57,signal));
            if(signal>.66)c=white;
            if(v>.76)c=mint;
        }
    }
    if(wind.z<0.){
        vec3 m=place.xyz-look*(place.y/look.y);
        vec4 wet=texture(foil,m.xz*vec2(.079,.11));
        if(wet.b+.32*wet.a<.28+.34*ramp(.0,4.,-p.y))discard;
        c=mix(mix(ink,sky,wet.g),c,.16+.36*wet.r);
        if(wet.a>.87)c=mint;
    }
    float depth=length(p-place.xyz);
    c=mix(c,mix(steel,pearl,ramp(-.13,.31,look.y)),.96*ramp(15.,108.,depth));
    color=vec4(c,1.);
}
