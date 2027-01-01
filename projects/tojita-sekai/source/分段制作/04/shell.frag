#version 330
//common
in vec3 W;
in vec4 D;
out vec4 color;
void main(){
    float t=D.x,u=D.y,a=D.z,k=D.w;
    vec3 d=normalize(W-place.xyz);
    vec3 n=normalize(cross(dFdx(W),dFdy(W)));
    vec3 r=reflect(d,n);
    vec2 pt=vec2(.5,.43)+vec2(r.x*.41,-r.y*.38);
    float gloss=texture(litho,pt).r;
    vec2 xy=vec2(1.76*t+.065*u,.5*u);
    vec4 p=texture(foil,xy*vec2(1.25,.51)+vec2(.0,.02));
    vec4 e=texture(foil,xy.yx*vec2(1.4,.68));
    vec2 face=vec2(.097+.69*t,.41+.36*u);
    vec3 line=texture(art,face).rgb;
    float shoreline=texture(city,face).r;
    float s=r.x*.34+r.y*.66+r.z*.42+.08*(p.a-.5);
    float edge=abs(u);
    vec3 metal=mix(night,steel,ramp(-.75,.31,s));
    metal=mix(metal,white,ramp(.28,.39,s));
    metal=mix(metal,ink,ramp(.5,.69,s));
    metal=mix(metal,cold,ramp(.77,.86,s));
    if(abs(s+.06)<.042)metal=white;
    if(abs(s-.78)<.012)metal=pearl;
    float ceramic=.28*shoreline+.38*p.r+.13*s+.136*e.b+.21*gloss;
    float w=clamp(.61*line.r+.38*p.g+.12*e.r,0.,1.);
    vec3 c=mix(deep,ink,ramp(.12,.43,ceramic));
    c=mix(c,cold,ramp(.48,.76,ceramic));
    c=mix(c,sky,.31);
    float offset=abs(u-.03*sin(t*6.28));
    if(slab==0&&action.w<.21){
        if(u<.64&&u>-.81)discard;
        c=mix(c,metal,.49);
    }
    if(slab==0&&action.w>=.21){
        c=mix(ink,vec3(.035,.458,.725),.43+.35*s+.41*shoreline);
        if(abs(u)<.66*action.w&&phase>=2 && mod(t*27.,1.)<.46)discard;
    }
    if(slab==1){
        if(edge>.91 || (u<.21+.33*sin(3.14159*(a-.067)/.41)&&u>-.83&&a>.067&&a<.434))discard;
        vec3 stone=mix(ink,pearl,ramp(.25,.82,w));
        stone=mix(stone,white,ramp(.62,.82,w));
        if(u>.24)stone=mix(white,pearl,p.a*.64);
        if(u<-.61)stone=mix(mint,sky,p.r+.15);
        if(a<.036||a>.44)stone=night;
        if(a>.41&&a<=.44)stone=white;
        if(abs(u-.22)<.047 || abs(u+.66)<.028)stone=ink;
        c=mix(stone,metal,.31+.35*k);
        if(k>.51)c=mix(c,rose,k);
    }
    if(slab>=2)c=mix(metal,pearl,.21);
    float flash=action.z-t;
    if(flash>.0&&flash<.067)c=mix(c,white,ramp(.065,.0,flash));
    if(flash>-.016&&flash<=0.)c=mix(rose,white,edge*.7);
    float l=dot(c,vec3(.23,.65,.12));
    if(phase==3)c=mix(mix(night,sky,ramp(.22,.37,l)),mix(mint,white,ramp(.7,.76,l)),ramp(.47,.52,l));
    if(phase==4){
        c=mix(night,ink,ramp(.22,.45,l));
        if(l>.66)c=white;
        if(l>.37&&l<.49)c=rose;
        if(slab==3)c=sky;
    }
    if(phase==5)c=mix(mix(deep,sky,ramp(.23,.51,l)),white,ramp(.54,.62,l));
    if(flash<.18&&flash>.098&&slab==1)c=mix(c,rose,.7);
    if(phase<=1){
        float depth=ramp(-1.41,-.26,W.y);
        c=mix(c,vec3(.052,.36,.76),.33*depth);
        if(W.y>.7)c=mix(c,mix(ink,steel,.7*gloss),.25);
    }
    c=mix(c,vec3(.023,.355,.593),.61*ramp(18.,70.,length(W-place.xyz)));
    color=vec4(c,1.);
}
