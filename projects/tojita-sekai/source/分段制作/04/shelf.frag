#version 330
//common
in vec2 local;
out vec4 color;
uniform sampler2D mist,foam;
float edge(float x,float y,float t){return 1.-smoothstep(t,t+.0015,abs(x-y));}
vec3 seaPrint(vec2 g,float v,float k){
    vec4 b=texture(foil,g*vec2(.182,.94)+.021*v);
    vec4 c=texture(foil,g.yx*vec2(.54,.165));
    float glow=ramp(.18,.85,.73*b.g+c.b*.42);
    vec3 wash=mix(ink,sky,glow);
    wash=mix(wash,mint,ramp(.6,.91,.64*c.g+.59*b.r));
    return mix(wash,white,ramp(.69,.97,b.r+.13*c.b+.08*k));
}
void main(){
    vec2 q=rot(-optic.w)*(local-aim.xy);
    vec3 ray=view(local);
    float t=(f-place.w)*.033;
    vec2 p=vec2(.5,.5)+.5*local*vec2(.5625,-1.);
    vec4 d=texture(foil,vec2(.096*q.x-.28*t,.33*q.y));
    vec4 rip=texture(foil,vec2(.31*q.x-.15*t,.54*q.y+t*.02)+d.a*.08);
    float seam=action.y;
    float lead=action.x;
    float dx=q.x-lead;
    float b=ramp(-.04,1.3,dx);
    float pressure=.36*sqrt(max(0.,dx))*b;
    float slope=seam-.052*q.x+.053*sin(q.x*2.56+t*2.)+.031*(d.g-.5);
    float h=q.y-slope;
    float cut=h-.215*pressure;
    float n=dx>0.?ramp(0.,.47,dx):0.;
    vec2 perspective=vec2(.479+.203*q.x-.053*t,.58-.264*q.y);
    vec3 clouds=texture(bay,vec2(.47+.17*q.x-.048*t,.442-.36*max(h,0.))).rgb;
    vec4 cliff=texture(city,vec2(.47+.154*q.x-.027*t,.62-.211*q.y));
    vec4 frieze=texture(litho,vec2(.52+.187*q.x-.063*t,.644-.25*q.y));
    vec3 air=mix(sky,white,ramp(.24,.86,clouds.g));
    if(phase==1)air=mix(vec3(.991,.872,.912),rose,ramp(.67,.32,clouds.g));
    float bell=.28*sin(5.6*q.x-2.6*t)+.31*cos(3.9*q.x+.13*t)+d.r;
    vec3 surface=seaPrint(vec2(q.x-.43*t,cut*2.),ramp(-.4,.22,h),bell);
    vec3 deepwater=vec3(.005,.03,.203);
    float oceanDepth=ramp(-2.,.1,h);
    vec3 c=mix(night,sky,oceanDepth*.89);
    c=mix(c,cold,ramp(.21,.91,oceanDepth)*.84);
    float rays=.81*(q.x-.43*q.y)+.1*bell;
    float beam=texture(foil,vec2(.06*t,.095*rays)).g;
    c+=vec3(.081,.26,.23)*sq(beam)*oceanDepth;
    float seamGlow=ramp(-.81,0.,h);
    float cl=cliff.r*.63+.33*rip.g;
    if(phase==1){
        c=mix(night,ink,oceanDepth);
        c=mix(c,sky,ramp(.34,.77,cl)*seamGlow);
    }
    vec3 chalk=mix(deepwater,vec3(.012,.422,.621),ramp(.31,.79,frieze.r));
    chalk=mix(chalk,cl<.45?ink:mint,ramp(.63,.83,frieze.r)*.48);
    float cover=ramp(.15,-.11,h)*ramp(.14,.41,frieze.a)*.77*ramp(-1.33,-.68,q.y);
    c=mix(c,chalk,cover);
    float shelf=ramp(.04,-.21,h)*(1.-cover);
    c=mix(c,mix(night,cold,cl),shelf*.47);
    float rim=cut+(n*(.24+.36*(.6*d.b+.32*rip.r)))*(.51+.33*sqrt(max(.0,dx)));
    if(cut>0.)c=air;
    if(cut<0.&&rim>-.092)c=surface;
    if(phase==1&&cut<0.&&rim>-.092)c=mix(night,rose,ramp(.34,.53,d.r));
    float lip=cut-.038*n*(d.r+.88*rip.b)*(.66+.47*dx);
    if(lip<.035&&lip>-.058-.06*b)c=mix(white,mint,.61*rip.g);
    if(rim>-.12&&rim<-.073)c=mix(mint,white,d.b);
    if(rim<-.12&&h>-.62&&cl>.644)c+=vec3(.061,.07,.06);
    // A ray skims the underside of the instantaneously departing ceramic.
    float d0=abs(h-.049+.07*n);
    c=mix(c,rose,edge(h,.101-.083*n,.006+.017*n)*ramp(-.06,.12,dx));
    if(phase>=2){
        vec2 v=vec2(.42,.49)+vec2(.22*ray.x,-.33*ray.y);
        vec3 depth=mix(vec3(.006,.032,.178),vec3(.012,.285,.642),ramp(-.65,.61,ray.y));
        float hatch=texture(mist,v+vec2(-t*.025,.18)).r;
        float skyLight=ramp(-.24,.21,ray.y);
        vec3 lit=vec3(.009,.441,.744);
        float shadow=0.;
        if(ray.y>-.18){
            float distance=abs(place.y)/max(.058,ray.y+.23);
            vec2 ceiling=place.xz+distance*ray.xz;
            vec4 print=texture(foil,ceiling*vec2(.082,.034)+.021*rip.r);
            shadow=.36*print.g+.38*print.b+.34*print.r;
            lit=mix(ink,cold,ramp(.25,.66,shadow));
            lit=mix(lit,mint,ramp(.54,.93,shadow));
            lit=mix(lit,white,ramp(.87,.92,shadow));
        }
        c=mix(depth,lit,skyLight*.84);
        c=mix(c,vec3(.027,.074,.321),.46*ramp(.31,.87,hatch));
        c+=vec3(.06,.15,.168)*sq(beam)*ramp(-.86,.4,ray.y);
        vec2 bp=vec2(.47+.414*ray.x-.012*t,.235-.57*ray.y);
        float g=texture(art,bp).r;
        float misty=ramp(-.03,-.58,ray.y);
        c=mix(c,mix(night,vec3(.022,.409,.601),g),misty);
        if(phase==3)c=mix(night,sky,ramp(.28,.66,c.g));
        if(phase==4)c=mix(vec3(.99,.98,1.),pearl,.42+.56*cl);
        if(phase==5)c=mix(rose,berry,ramp(.32,.94,c.b));
        if(phase==6)c=mix(vec3(.013,.122,.513),vec3(.032,.787,.739),ramp(-.42,.73,ray.y)+.14*d.r);
    }
    color=vec4(c,1.);
}
