#version 330
//sky05
//paper
uniform vec4 ride;
uniform int locus;
in vec4 vein,kind;
in float distanceZ;
flat in vec2 dye;
out vec4 color;

float band(float edge,float x){
    float width=clamp(.52*fwidth(x),.002,.48);
    return smoothstep(edge-width,edge+width,x);
}
void main(){
    float t=vein.x,x=vein.y,z=vein.z,seed=vein.w;
    float rank=kind.x;
    float pass=locus==0?floor(ride.w+.14):0.;
    bool cool=dye.x>0.;
    bool petal=(seed>.69&&rank>0.);
    if(locus==2&&rank>0.)cool=(seed<.44);
    vec3 shadow=vec3(.019,.066,.359);
    vec3 underside=vec3(.058,.196,.638);
    vec3 body=cool?mix(vec3(.015,.257,.826),vec3(.02,.746,.821),seed):
                   mix(vec3(.61,.077,.47),vec3(.996,.205,.486),seed);
    vec3 rim=cool?vec3(.33,.998,.817):vec3(1.,.695,.819);
    vec3 glint=cool?vec3(.82,.997,1.):vec3(1.,.947,.938);
    vec3 back=cool?copper:signal;
    if(petal && locus==0)body=mix(underside,back,.73);
    if(locus==0&&cool){
        body=mix(body,rim,.16+.37*ss(.54,.89,seed));
        underside=mix(underside,azure,.21);
    }
    if(pass==1.||pass==3.){
        shadow=mix(Prussian,body,.27);
        underside=mix(dusk,back,.29);
        body=mix(body,glint,.27);
        rim=milk;
    }
    if(pass==2.){
        shadow=ink;underside=Prussian;body=mix(Prussian,back,.25);
        rim=ice;
    }
    if(locus==1){
        body=mix(body,Prussian,.12);
        if(rank>.5&&t<1.&&kind.z>.34){
            body=mix(body,rim,.46);
            underside=mix(underside,back,.32);
        }
    }

    // Cleavage planes, internal sliver and a tilted polished terminal face.
    float s=x*(seed>.58?1.:-1.);
    float heel=t-.048*s;
    float head=band(.74+.12*seed,heel+.037*z);
    float slice=band(.906,t+.071*s);
    float keystone=band(-.28,x);
    vec3 c=mix(underside,body,.22-.32*z+.13*s);
    c=mix(c,body,keystone*.87);
    c=mix(c,shadow,band(.79,x)*.98);
    c=mix(c,rim,(1.-band(-.84,x))*.91);
    c=mix(c,glint,(1.-band(.079,abs(x+.177)))*.97);
    c=mix(c,glint,.65*(1.-band(.048,abs(x-.81))));
    c=mix(c,mix(back,glint,.67),head*(.38+.44*band(.04,x)));
    c=mix(c,body,slice*.46);
    c=mix(c,mix(body,shadow,.59),ss(.1,.57,z));

    // Growth lamellae and a few bifurcating internal fractures, all clipped
    // to the prism itself. Fade subpixel detail before it becomes line noise.
    float detail=ss(.25,.035,fwidth(x));
    vec2 uv=vec2(t*1.52,.26*x)+vec2(seed,dye.y);
    vec4 fibre=texture(filament,uv*.81);
    vec4 glaze=texture(paint,uv*.68);
    vec4 press=texture(foil,uv*vec2(2.11,.86));
    float stepT=t+.103*(abs(x+.19)+glaze.b*.09)+seed*7.;
    float edge=fract(stepT*7.1);
    float lamina=ss(.04,.004,edge)*ss(.12,.024,fwidth(stepT)*7.1);
    float etch=abs(s-.48+.095*fibre.a+.37*(t-.17));
    float fissure=1.-band(.022,etch);
    c=mix(c,glint,.52*detail*fissure*ss(.23,.5,press.b));
    c=mix(c,rim,detail*lamina*.18);
    c+=detail*(.12*(glaze.r-.44)+.098*(press.g-.51)+.095*(fibre.r-.43));
    // Long oblique planes visible inside the polished shaft. One plane
    // turns skywards, the adjacent facet catches the complementary plate.
    float a=fract(seed*9.71);
    float depth=t-.31-.21*a;
    float break1=abs(x+.21-1.83*depth);
    float break2=abs(x-.68+2.2*depth);
    float plateMask=(1.-band(.46-.47*abs(depth),break1))*band(-.10,x);
    vec3 bounce=pass==2.?dusk:cool?copper:mix(signal,ice,.21);
    c=mix(c,bounce,.61*plateMask*detail);
    c=mix(c,shadow,.72*detail*(1.-band(.22,break2))*band(-.06,x));
    c=mix(c,rim,.73*detail*(1.-band(.033,abs(x+.61-.31*t))));
    c=mix(c,ice,.89*(1.-band(.031,abs(break2-.22)))*detail*keystone);
    float smallFace=abs(x-.16+4.*depth);
    c=mix(c,mix(glint,bounce,.42),.67*detail*(1.-band(.09,smallFace))*band(.01,x));
    c=mix(c,shadow,.59*ss(.087,.96,kind.y));

    // The first prism below a bud is in shadow, with a short cut facet
    // catching light just as the child's foot emerges from the main ridge.
    float contact=1.-ss(.024,.193,t+.056*x);
    if(rank>.5){
        c=mix(c,shadow,.5*contact);
        c=mix(c,rim,.52*(1.-band(.011,abs(heel-.171)))*detail);
    }else if(locus==1){
        c=mix(c,mix(body,shadow,.55),.26*contact);
        c=mix(c,rim,.69*(1.-band(-.06,t-.12*abs(x))));
    }
    float fogK=locus==1?.82*ss(12.,37.,distanceZ):.78*ss(10.,43.,distanceZ);
    color=vec4(mix(c,milk,fogK),1.);
}
