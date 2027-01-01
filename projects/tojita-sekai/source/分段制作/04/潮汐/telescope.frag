#version 330
//ink
in vec2 screen;
out vec4 color;
vec3 exposure(vec2 p){
    return texture(guide,vec2(.5)+p*vec2(.28125,.5)).rgb;
}
void main(){
    vec2 p=screen-aperture.xy;
    float r=length(p), d=r/aperture.z;
    vec2 dir=p/max(.001,r);
    float a=atan(p.y,p.x);
    float spin=optic.x*.18+optic.y*.17;
    float shutter=sp(5372.,5375.,f);
    float impact=sp(5372.6,5385.,f);
    float dist=abs(r-aperture.z);
    float sheet=sp(5402.,5413.,f);
    float plate=sp(5416.,5417.,f)*(1.-sp(5457.,5463.,f));
    float open=sp(5442.,5453.,f);
    float hit=sp(5393.8,5398.,f);
    vec3 col=exposure(screen);
    vec3 dye=mix(cherry,mint,sp(-.39,.28,dir.x-.19*dir.y));
    // A short-duration shutter follows only the water rushing past, not the sky.
    float lag=.027*shutter*sp(1.,1.54,d)*(.32+.68*abs(sin(8.*a+.39)));
    vec3 smear=vec3(.0);
    for(int j=0;j<6;j++)smear+=exposure(screen-dir*float(j)*lag);
    col=mix(col,smear/6.,.51*sp(.0,.024,lag)*(1.-sheet));

    vec2 weld=p-vec2(.0,aperture.z);
    float strength=shutter*(1.-impact);
    col=star(weld,col,strength,.26+.18*impact);
    col+=vec3(.8,.92,1.)*strength*exp(-abs(weld.y)*69.-abs(weld.x)*3.3);
    float arc=r-aperture.z;
    float crest=arc-1.12*impact;
    col=mix(col,dye,shutter*thread(crest,.012)*(1.-impact));
    col=mix(col,snow,shutter*thread(crest+.032,.005)*(1.-impact));
    float glass=sp(.098,.014,dist);
    col+=vec3(.26,.46,.56)*glass*(strength+.49*hit*(1.-sheet));
    float lead=sp(5380.,5386.,f)*(1.-sp(5401.,5407.,f));
    float slide=1.93*sp(5380.,5408.,f);
    vec2 uv=rot(-.36*slide)*p;
    float n=atan(uv.y,uv.x);
    float orbit=.92-.57*slide+.15*sin(2.*n-.73*slide);
    float current=abs(d-orbit);
    float shear=.16*lead*sp(.17,.0,current)*sp(.98,.74,d);
    vec2 a0=rot(shear)*p*(1.+.22*shear);
    col=mix(col,exposure(a0+aperture.xy),sat(shear*8.));
    col=mix(col,mix(dye,snow,.56),lead*thread(current,.005)*sp(.97,.68,d));

    vec3 through=col;
    // The inner print is made from the same negative and etching as the 03 aperture.
    vec2 skew=rot(spin)*p/max(.001,aperture.z);
    float pupil=.23+.065*sin(.88*optic.y)-.11*sp(5430.,5442.,f)+.10*open;
    float ripple=sin(3.*a+spin)*sin(2.*a-spin);
    vec4 lines=texture(rays,vec2(.5)+skew*vec2(.49,-.49));
    vec4 chalk=texture(paper,vec2(.21+.18*d,a*.31+.027*optic.x));
    float k=sp(.0,.26,abs(dir.y));
    vec3 etch=tint(.16+.82*lines.r,ink,indigo,mix(lapis,dye,k),snow);
    float inked=sp(pupil,pupil+.33,d)*sp(.99,.87,d);
    col=mix(col,etch,sheet*inked*(.53+.45*plate)*lines.a);
    float sector=fract((a+.14)*6./PI);
    float index=floor((a+.14)*6./PI);
    float cue=mod(index+6.,5.);
    float flap=sp(cue-.03,cue+.8,optic.y);
    float ray=sin(sector*PI);
    float blade=.9-.54*flap*ray-.092*ripple;
    float travel=.72*flap+.28*sp(5434.,5440.,f);
    if(f>=5417. && f<5463.){
        float v=(d-blade)*1.7;
        vec2 sculpt=vec2(sector,.9-v);
        vec4 petal=texture(petals,sculpt);
        vec3 lobe=tint(.24*chalk.b+.72*petal.r,ink,indigo,mix(dye,mist,.22),snow);
        float image=sp(-.06,.002,v)*sp(.992,.945,d)*sp(.01,.34,ray);
        col=mix(col,lobe,plate*travel*image*petal.a);
        col=mix(col,snow,thread(v,.008)*plate*travel*sp(1.,.8,d));
        // These are cutouts in the exterior wave, not a fading grey sunburst.
        float lift=sp(1.02,1.15,d)*sp(1.02+.74*flap,1.15+.74*flap,d+.17*ray);
        float sliver=sp(.26,.29,ray)*sp(.84,.80,ray);
        float alt=mod(index,2.);
        float key=.35*chalk.g+.74*col.g;
        vec3 print=tint(key,ink,indigo,mix(dye,mist,.52*alt),snow);
        float etchMask=plate*flap*lift*sp(.0,.45,abs(dir.x));
        col=mix(col,print,sliver*etchMask);
        col=mix(col,mix(snow,dye,alt),thread(ray-.29,.022)*etchMask);
        float hot=sp(5424.,5435.,f)*(1.-sp(5444.,5456.,f));
        col=mix(col,tint(1.-.83*col.g,ink,indigo,cyan,snow),hot*sp(pupil+.022,pupil-.027,d));
        col=mix(col,snow,thread(d-pupil,.009)*plate);
        col=star(p,col,plate,.15+.034*sin(1.4*optic.y)+.15*open);
        if(f>=5443.)col=mix(col,through,sp(-.025,-.012,opening(p)));
    }
    color=vec4(col,1.);
}
