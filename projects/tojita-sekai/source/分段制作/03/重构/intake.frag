uniform sampler2D registerMap;
#ifdef INLAY
uniform sampler2D shoulders;
uniform mat4 inverseCel;
#endif
void main(){
    vec2 pos=uv*vec2(1.43,1.58);
    vec2 p=pos*plate;
    float touchY=801.-615.*604./956.-2.;
    float a=e(3452.,3458.), b=e(3457.,3474.);
    float u=e(3466.,3493.), k=e(3479.,3505.);
    float y0=touchY+17.*u-48.*k;
    float y=p.y-y0;
    vec2 water=vec2(p.x,y+421.);
    vec3 natural=seaView(water+vec2(38.*u+79.*k,0.));
    vec3 printBack=texture(registerMap,vec2(pos.x,1.-pos.y)).rgb;
    float grain=noise(p*.029);
    float travel=p.x-399.;
    float flare=travel-612.*b;
    float below=y+.0027*travel-3.6*b;
    float core=box(travel,-23.-121.*b,13.+650.*b,7.)*a;
    float r=length(vec2(flare*.38,below));
    float strain=e(3465.,3484.);
    float slope=abs((p.x-984.)*.001);
    float sweep=e(3470.,3482.);
    float edge=-12.+sweep*sweep*(54.+677.*sweep)-abs(y)*(.77+.27*slope)+grain*27.*sweep;
    edge+=sweep*(p.x-680.)*.096;
    float opened=cut(-4.,1.,edge);
    vec3 beneath=mix(natural,printBack,opened);
    float reflected=step(0.,y)*cut(.72,.97,lum(natural))*.37;
    beneath=mix(beneath,natural,reflected*opened*(1.-sweep));
    if(abs(edge)<3.+3.*grain)beneath=mix(beneath,vec3(1.,.93,.61),u);
    vec3 c=portScene(water,beneath);
    // The nacre and its support register at different rates as the light reaches the clamp.
    if(surfaceHit){
        float edge=321.*u+571.*k-abs(y+.3*(p.x-901.)+.047*p.y)-26.*(1.+grain);
        float v=lum(c);
        float deep=1.-cut(.59,.81,v);
        float shine=cut(.815,.92,v);
        vec3 pigment=mix(vec3(.05,.055,.262),vec3(.07,.21,.826),cut(.11,.66,v));
        pigment=mix(pigment,vec3(.997,.83,.48),1.-deep);
        pigment=mix(pigment,vec3(.997,.991,.869),shine);
        if(c.r>1.28*c.g) pigment=mix(vec3(.65,.016,.26),vec3(1.,.18,.114),v);
        if(c.r>.56&&c.b>.6) pigment=mix(pigment,vec3(.991,.31,.04),(.9-v)*.69);
        if(abs(edge)<5.)pigment=vec3(1.,.992,.776);
        c=mix(c,pigment,cut(-16.,32.,edge)*e(3470.,3488.));
    }
    float spark=a*(1.-e(3474.,3487.));
    float glint=exp(-r/(12.+19.*b))*spark;
    float filament=(1.-cut(.53,2.33,abs(below)))*core*(1.-e(3470.,3483.));
    float fillet=band(below+.11*(p.x-369.),.47,1.61)*exp(-r/49.)*spark;
    float facet=band(below,1.7+3.*exp(-r/35.),1.9)*core;
    c=mix(c,vec3(.89,.093,.32),.92*facet*(1.-e(3471.,3482.)));
    c+=vec3(1.,.72,.19)*glint;
    c=mix(c,vec3(1.,.994,.813),max(filament,fillet));
    float g=.026*dust(floor(p)+mod(floor(f/3.),31.));
    float l=texture(typeMap,pos).r*(1.-e(3458.,3481.));
    color=vec4(mix(c,vec3(11.,30.,93.)/255.,l)+g,surfaceHit?1.:0.);
#ifdef INLAY
    if(surfaceHit && f>=3474.){
        vec2 local=(inverseCel*vec4((pos-.5)*vec2(3.55555556,-2.),0.,1.)).xy;
        float cel=texture(shoulders,local*vec2(.5,-.5)+.5).a;
        if(f>=3483.)color.a=carrierInk*.25;
        if(cel>.47 && pos.x<.394 && opened>.6)color=vec4(printBack,0.);
    }
#endif
}
