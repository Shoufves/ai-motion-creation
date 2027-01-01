#version 330
//common
uniform vec4 land,beat;
in vec2 screenPos;
in vec3 world;
in vec4 relief,zone;
out vec4 color;
const vec3 violet=vec3(.275,.091,.88);
float streak(float p,float c,float w){
    return 1.-ramp(w,w+max(.00001,fwidth(p)),abs(p-c));
}
vec3 atmosphere(vec3 d){
    vec3 sun=d;
    sun.xz=rot(optic.y*.76)*sun.xz;
    vec2 uv=vec2(.46+sun.x*.336,.626-.59*sun.y);
    vec3 S=texture(bay,uv).rgb;
    float t=texture(litho,uv).r;
    vec3 base=mix(mix(sky,pearl,ramp(.031,.92,t)),S,.57);
    base=mix(base,white,ramp(.77,.83,t));
    if(phase==1)base=mix(night,sky,ramp(.03,.81,t));
    if(phase==2)base=mix(white,mint,ramp(.13,.89,t));
    if(phase==3)base=mix(berry,rose,ramp(.06,.73,t));
    if(phase==4)base=mix(night,ink,ramp(.17,.59,t));
    return base;
}
vec3 ocean(vec3 p,vec3 d){
    vec4 line=texture(foil,p.xz*vec2(.026,.012));
    vec4 ache=texture(foil,p.xz*vec2(.062,.089)+.021*line.a);
    float l=.35*line.b+.32*line.r+.12*ache.a+.24*ache.r;
    vec3 c=mix(ink,sky,ramp(.15,.668,l));
    c=mix(c,cold,.56*ramp(.37,.84,line.r));
    c=mix(c,white,.94*ramp(.732,.89,l));
    if(phase==1)c=mix(ink,night,ramp(.086,.55,l));
    if(phase==2)c=mix(pearl,white,ramp(.36,.899,l));
    if(phase==3)c=mix(ink,night,ramp(.26,.53,l));
    if(phase==4)c=mix(ink,violet,ramp(.48,.74,l));
    return c;
}
void main(){
    float u=relief.x,v=relief.y,a=relief.z,b=relief.w;
    if(slab==0){
        vec3 d=view(screenPos);
        vec3 c=atmosphere(d);
        if(d.y<0.){
            vec3 p=place.xyz-d*(place.y/d.y);
            c=mix(ocean(p,d),atmosphere(vec3(d.x,0.,d.z)),ramp(.089,.004,-d.y));
        }
        color=vec4(c,1.);
        return;
    }
    vec3 look=normalize(world-place.xyz);
    float dist=length(world-place.xyz);
#ifdef WINDWARD
    vec3 anchored=edged(world);
    look=normalize(anchored-place.xyz);
    dist=length(anchored-place.xyz);
#endif
    vec3 c=white;
    float mist=ramp(action.x,action.x*2.8,dist);
    if(slab==1||slab==2){
        float push=zone.x;
        float crest=zone.y;
        float energy=zone.z;
        float side=zone.w;
        float x=world.x,z=world.z;
        vec4 line=texture(foil,vec2(x*.063+.08*side,.41*v+.056*world.y+.018*z));
        vec4 foam=texture(foil,vec2(x*.025,.013*x+.14*z+.021*world.y)+.027*line.b);
        vec4 etch=texture(foil,vec2(x*.07,.063*world.y-.161*v+.033*z));
        float stroke=.35*line.r+.23*foam.b+.31*etch.r+.24*foam.a;
        float edge=v+.042*line.b+.033*etch.a;
        float tone=.39*line.a+.52*foam.b+.26*etch.r;
        vec3 dye=side<0.?mint:rose;
        if(phase==4)dye=side<0.?rose:mint;
        vec3 face=mix(ink,sky,ramp(.36,.74,tone));
        if(edge<.31)face=mix(night,ink,ramp(.34,.74,stroke));
        if(edge<.021)face=white;
        if(edge>.44)face=mix(sky,cold,ramp(.33,.71,tone));
        if(edge>.56)face=mix(ink,dye,ramp(.37,.76,stroke));
        if(edge>.62)face=mix(steel,white,ramp(.56,.76,stroke));
        if(edge>.74)face=mix(ink,sky,ramp(.27,.61,stroke));
        if(phase==2){
            face=edge<.34?night:ink;
            if(edge>.44)face=side>.0?rose:cold;
            if(edge>.61)face=sky;
            if(edge>.67)face=night;
        }
        if(phase==1||phase>=3){
            face=edge+.074*line.b<.436?night:dye;
            if(edge>.53)face=mix(white,dye,ramp(.36,.66,tone));
            if(edge>.706)face=ink;
            if(phase==3)face=mix(face,pearl,.29*ramp(.37,.77,tone));
        }
        float shell=edge+.055*line.r;
        face=mix(face,white,streak(shell,.56,.019)*ramp(.14,.62,etch.g));
        face=mix(face,dye,streak(shell,.164,.018));
        face=mix(face,white,.63*streak(shell,.199,.006));
        float wet=push*ramp(.89,.761,v);
        if(slab==1){
#ifdef WINDWARD
            // The extended outer sea shares the lip mesh, not its wedge of ink.
            float fan=max(0.,a)*(.51+.13*action.y)+1.35*sqrt(max(a,.0))+.73;
            wet*=ramp(1.23,.61,abs(z)/fan+.08*(foam.b-.5));
#endif
            c=mix(ocean(world,look),face,wet);
            float crev=ramp(.08,.0,abs(world.z-.031*line.b))*ramp(.72,1.73,a)*ramp(.22,.63,stroke);
            c=mix(c,white,crev);
            c=mix(c,night,.61*ramp(.0,-1.2,a)*ramp(1.34,.08,abs(z))*ramp(-4.,-1.,a));
            if(a<-.06&&world.y<-.7)discard;
        }else{
            if(a<=0.)discard;
            float e=stroke+.046*sin(4.*b)-.059*b;
            if(e<.43+.23*v)discard;
            c=mix(dye,ink,ramp(.33,.75,tone));
            if(phase==2)c=mix(ink,night,ramp(.29,.67,tone));
            if(v>.43&&phase!=2)c=mix(dye,white,ramp(.56,.84,stroke));
        }
        mist=.68*ramp(action.x*.94,action.x*2.14,dist)*ramp(-.151,-.038,look.y);
#ifdef WINDWARD
        if(slab==1){
            float lat=abs(world.z);
            float altitude=ramp(14.,55.,lat);
            float surf=lat*.017+.11*riseAlong(x,side)+.031*zone.y-.059*line.b;
            float impression=texture(city,vec2(.007*x+.13*side,.008*lat+.027*etch.b)).r;
            float heat=.43*impression+.24*line.g+.34*etch.b+.23*foam.a;
            vec3 ink0=mix(ink,sky,ramp(.22,.68,heat));
            ink0=mix(ink0,cold,ramp(.54,.78,heat));
            ink0=mix(ink0,white,ramp(.6,.92,heat+.13*line.a));
            if(phase>0){
                ink0=mix(phase==2?pearl:night,phase==2?sky:ink,ramp(.39,.83,heat));
            }
            if(surf>.891&&surf<1.21){
                vec3 edge0=mix(ink,dye,ramp(.42,.78,heat));
                if(surf>.93&&surf<.976)edge0=white;
                ink0=mix(ink0,edge0,ramp(.36,.76,stroke));
            }
            float farCoast=(1.-wet)*altitude*ramp(2.01,1.29,surf);
            c=mix(c,ink0,farCoast*(phase>0?.61:.79));
            mist=.88*ramp(action.x*1.15,action.x*2.9,dist)*ramp(-.41,.036,look.y);
        }
#else
        if(look.y<-.001&&slab==1){
            vec3 ground=place.xyz-look*(place.y/look.y);
            vec3 base=mix(ocean(ground,look),atmosphere(vec3(look.x,0.,look.z)),ramp(.089,.004,-look.y));
            float weight=ramp(-3.,-.11,a)*ramp(1.,.826,v);
            c=mix(base,c,weight);
            mist*=weight;
        }
#endif
    }else if(slab==3){
        float m=floor(4.*u);
        float front=fract(u*4.);
        float key=mod(a,9.);
        float shine=texture(foil,vec2(front*.16,v*.53+a*.42)).r;
        float window=texture(city,vec2(.1+.067*mod(a,8.)+.125*front,.91-.63*v)).r;
        vec3 fill=mix(ink,steel,step(1.,m));
        if(m<.5)fill=mix(steel,pearl,shine);
        if(m==2.||v>1.)fill=mix(pearl,white,shine);
        if(front<.075)fill=white;
        if(a>.5&&key<1.&&v>.61&&v<.69)fill=cold;
        if(key>5.&&v<.65)fill=mix(fill,night,ramp(.42,.58,shine));
        float chips=ramp(.39,.651,window);
        c=mix(fill,fill*mix(.27,1.19,chips),.88);
        if(front<.043)c=white;
        if(front>.93&&v<.96)c=night;
        if(v<.31)c=mix(ink,c,ramp(.07,.28,v));
        if(v>.78&&v<.817&&key<3.)c=mint;
        if(phase>0)c=mix(night,phase==2?sky:white,ramp(.47,.59,window+m*.077));
        if(v>1.)c=mix(ink,white,ramp(.25,.71,window));
        if(phase==0)c=mix(c,mix(steel,pearl,.54),ramp(7.,104.,dist)*.72);
        c=mix(c,pearl,.38*ramp(.29,.06,v));
#ifdef WINDWARD
        c=mix(c,phase==2?sky:ink,.76*ramp(.59,.05,world.y));
#else
        if(world.y<.14&&phase!=2)c=pearl;
#endif
    }else if(slab==4){
        vec4 q=texture(art,vec2(u,v));
        if(q.a<.44)discard;
        c=mix(ink,steel,ramp(.15,.53,q.r));
        c=mix(c,pearl,ramp(.38,.83,q.r));
        c=mix(c,white,ramp(.65,.78,q.r));
        if(phase==1||phase==4)c=mix(ink,mint,ramp(.42,.78,q.r));
        if(phase==2)c=mix(sky,white,ramp(.49,.81,q.r));
        if(phase==3)c=mix(rose,white,ramp(.2,.72,q.r));
        mist*=.45;
    }else if(slab==5){
        c=b>.24?white:mint;
        if(phase==2)c=ink;
        if(b<.12)c=rose;
    }else{
        float h=v;
        c=mix(steel,white,ramp(-.93,-.4,h));
        if(h>.49)c=night;
        if(h>.64)c=mix(ink,sky,ramp(-.51,.83,a));
        if(u>.129&&u<.23&&h>-.14)c=rose;
        if(h>.86||abs(h-.318)<.044)c=white;
    }
    c=mix(c,atmosphere(look),mist*.92);
    color=vec4(c,1.);
}
