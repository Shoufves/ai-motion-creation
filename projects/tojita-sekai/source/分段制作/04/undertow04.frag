#version 330
//common
in vec4 layer,form;
in vec3 W;
in vec2 panel;
out vec4 color;

vec3 skyprint(vec3 look){
    vec2 skyUV=vec2(.53+.41*look.x,.74-.89*look.y);
    vec3 water=texture(bay,clamp(vec2(.51+.39*look.x,.44-.52*look.y),.001,.999)).rgb;
    float l=texture(litho,clamp(skyUV,.001,.999)).g;
    float c=texture(pall,clamp(vec2(.43-.49*look.x,.81-.71*look.y),.002,.998)).r;
    float coverage=max(l,c*.78);
    vec3 grad=mix(blue,deep,rise(.0,.52,look.y));
    grad=mix(grad,mix(blue,ice,rise(.19,.5,coverage)),rise(.14,.4,coverage));
    grad=mix(grad,snow,rise(.61,.92,coverage));
    grad=mix(grad,water,.17+.31*light.y);
    if(phase==1)grad=mix(pink,snow,rise(.22,.65,coverage));
    if(phase==2)grad=mix(snow,mix(foam,ink,c),rise(.37,.63,coverage));
    if(phase==3)grad=mix(deep,mix(blue,water,.4+.46*light.w),.68+.32*light.w);
    if(look.y<.03){
        vec2 p=look.xz*vec2(.312,.34)/(.08-look.y);
        float a=texture(foil,p).r;
        vec3 farsea=mix(ink,pool,rise(.21,.66,a));
        if(phase==2)farsea=mix(ink,blue,a);
        grad=mix(grad,farsea,rise(.028,-.11,look.y));
    }
    return grad;
}
float stroke(float x,float w){return rise(w+max(fwidth(x),.000013),w,abs(x));}
void main(){
    if(slab==0){color=vec4(skyprint(view04(panel)),1.);return;}
    float u=layer.x,v=layer.y,z=layer.z,bank=layer.w;
    float t=action.w;
    float angle=form.x,load=form.y,aft=form.z;
    vec3 eye=normalize(W-place.xyz);
    float dist=length(W-place.xyz);
    vec3 positive=bank<0.?pink:foam;
    vec3 negative=bank>0.?pink:foam;
    if(slab==7){
        vec3 c=mix(ice,snow,rise(-.47,-.04,v));
        float h=v+.24*u;
        if(h<-.34||h>.49)c=deep;
        if(h<-.62)c=mix(ink,blue,.45);
        if(h>.49)c=mix(ink,blue,u);
        if(v>.85||abs(v-.15)<.028)c=snow;
        if(u>.121+.058*h&&u<.221+.058*h)c=pink;
        color=vec4(c,1.);
        return;
    }
    if(slab==9){
        vec4 smear=texture(foil,vec2(u+.04*t,.24*v));
        if(v<.2*smear.r||v>.704+.31*smear.b)discard;
        color=vec4(v>.69?pink:v<.24?foam:snow,1.);
        return;
    }
    vec3 c;
    vec2 xy=vec2(u,v);
    if(slab<=2){
        vec4 a=texture(foil,vec2(v*.044+t*.022,1.56*u+bank*.31));
        vec4 b=texture(foil,vec2(v*.086+u*.16+t*.031,u*7.43+.053*a.a));
        vec4 d=texture(foil,vec2(v*.221-.02*t,.71*u+.093*b.a));
        float pressure=rise(.01,1.41,aft);
        float wear=.28*a.r+.34*a.g+.21*b.r+.35*d.b;
        float dh=.46*a.b+.41*d.r+.31*b.b;
        float strata=u+.021*(wear-.52)+.028*sin(.6*v+bank+u*3.1-.11*t);
        vec3 norm=normalize(cross(dFdx(W),dFdy(W)));
        float inc=.5+.5*dot(norm,normalize(vec3(-.7,.6,.3)));
        float glint=.29*inc+.48*wear+.22*b.g+.19*a.a;
        vec3 base=mix(deep,blue,rise(.35,.55,glint));
        base=mix(base,pool,rise(.52,.81,glint));
        base=mix(base,ice,rise(.714,.9,glint+.071*b.a));
        float rough=.51*b.r+.32*d.a+.37*wear;
        vec2 coord=vec2(.571+.032*v-.013*t+bank*.21,.83-.74*u+.043*a.r);
        float ruins=texture(city,coord).r;
        float rock=texture(under,vec2(coord.x,.36+u)).r;
        float shell=texture(cliff,vec2(.86-.92*u+.12*a.a,.37+.029*v)).r;
        float shoal=rise(.31,.77,ruins*.42+rock*.25+shell*.24+rough*.39);
        vec3 dark=mix(deep,ink,.21+shoal*.81);
        vec3 coast=mix(dark,blue,rise(.12,.32,ruins+.22*wear));
        coast=mix(coast,pool,rise(.42,.63,ruins+.22*wear));
        coast=mix(coast,ice,rise(.6,.74,ruins+.22*wear));
        float surf=sin(6.72*strata+1.46*load+.071*v);
        c=mix(base,coast,rise(.1,.6,strata)*(.34+.66*min(load,1.)));
        c=mix(c,deep,.75*rise(.17,.32,strata)*rise(.63,.31,strata));
        if(strata>.28&&strata<.38)c=mix(deep,positive,rise(.47,.73,rough));
        if(strata>.39&&strata<.427)c=mix(deep,ice,rise(.31,.63,dh));
        if(strata>.432&&strata<.461)c=positive;
        c=mix(c,mix(ink,blue,shell),rise(.681,.826,strata));
        if(strata>.821)c=mix(ink,positive,rise(.27,.74,dh));
        if(strata>.892)c=mix(c,snow,rise(.38,.78,wear));
        c=mix(c,snow,stroke(strata-.426,.0036));
        c=mix(c,foam,stroke(strata-.215-.021*surf,.004)*rise(.49,.64,rough));
        float seafoam=rise(.71,.941,glint+.131*d.g);
        c=mix(c,snow,seafoam*.81);
        float crest=rise(.91,.98,u+.058*(rough-.42));
        c=mix(c,snow,crest);
        if(strata>.957&&u+.082*d.g>1.027)discard;
        if(u<.155){
            float w=u+.028*(wear-.55);
            vec3 race=mix(deep,ink,dh);
            if(w>.042)race=mix(ink,positive,rise(.29,.66,dh));
            if(w>.075)race=mix(deep,foam,rise(.41,.74,rough));
            if(w>.104)race=mix(ice,snow,rough);
            if(w>.128)race=mix(ink,blue,dh);
            if(w>.047&&w<.137)race=mix(race,snow,rise(.53,.86,rough+.17*b.r));
            c=mix(c,race,pressure*rise(.155,.121,u));
        }
        if(slab==2){
            if(rough+.23*a.a<.73+.21*(1.-z))discard;
            c=mix(foam,snow,rise(.55,.83,rough));
        }
        if(phase==1||phase==2){
            float l=dot(c,vec3(.31,.57,.12))*.72+.21*dh+.12*ruins;
            if(phase==1){
                c=mix(deep,blue,rise(.22,.43,l));
                if(l>.48)c=positive;
                if(l>.67)c=snow;
            }else{
                c=mix(deep,ink,rise(.24,.41,l));
                if(l>.44)c=bank<0.?foam:pink;
                if(l>.53)c=snow;
            }
        }
        c=mix(c,snow,light.z*.33*rise(.35,.9,glint));
    }else if(slab==3){
        float k=texture(foil,vec2(1.23*u-.017*t,.18*v+.19*z)).r;
        if(v>.38&&k<.383)discard;
        c=mod(z,4.)<.5?positive:mix(blue,snow,k);
        if(v<.15)c=ink;
        if(v>.73&&mod(z,3.)<1.)c=negative;
    }else if(slab==4){
        c=mod(z,5.)<.5?positive:snow;
    }else if(slab==5){
        vec4 h=texture(foil,vec2(7.31*u+.41*bank,.53*v-.07*t));
        vec4 p=texture(foil,vec2(.24*z-.071*t,2.1*v+.17*h.r));
        float foamLine=.63*h.g+.64*p.b+.32*h.r+.2*sin(z*.6+bank);
        if(v>.32+.57*foamLine||foamLine<.19+.43*v||form.z<.2)discard;
        c=mix(ink,positive,rise(.27,.71,foamLine));
        if(v>.21)c=mix(positive,snow,rise(.43,.89,foamLine+.21*p.r));
    }else{
        float horizontal=bank>0.?u:1.-u;
        vec4 b=texture(art,vec2(.03+.93*horizontal,1.-v));
        if(b.a<.51)discard;
        c=mix(deep,blue,rise(.16,.72,b.r));
        if(b.r>.69)c=snow;
        if(phase==1||phase==2)c=mix(deep,positive,rise(.43,.89,b.r));
        if(slab==8)c=mix(blue,snow,rise(.12,.51,b.r));
    }
    color=vec4(mix(c,skyprint(eye),.93*rise(31.,82.,dist)),1.);
}
