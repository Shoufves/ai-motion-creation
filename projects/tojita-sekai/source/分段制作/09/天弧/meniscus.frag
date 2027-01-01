uniform vec4 bulb;
uniform vec2 strand;
float ellipse(vec2 q){
    return length(q*vec2(1.0,.936));
}
vec3 press(vec2 p,float t){
    vec2 z=rot(-.27+.25*ss(6.,38.,t))*p;
    float drop=ss(0.,16.,t);
    float g=ss(8.,51.,t);
    float across=.29*hit.x+t*.009;
    float lag=fract(.5*hit.z+.066*t);
    z+=vec2(-.124,.053)*hit.z;
    vec2 waves=vec2(z.x+.117*across,z.y-.056*across);
    vec3 v=glass(waves*.92+vec2(-.09,-.182));
    float a=lum(v);
    vec3 sky=mix(night,mix(lapis,v,.71),ss(.014,.48,a));
    vec3 salt=mix(alba,vec3(.419,.861,.937),ss(.09,.43,a)*.72);
    float welt=p.y-distanceToLid(p.x)+.42*g+.73*drop;
    float b=ss(-.005,.002,.161+z.y+.719*z.x-.86*g+.221*a-.05*hit.y);
    vec3 c=mix(sky,salt,b);
    c=mix(c,nitrate(v,waves),.741*ss(.216,.372,a));
    float d=z.y+.43*z.x+.084*sin(z.x*4.+t*.033)+.087*hit.x-.58;
    float e=ss(-.132,.113,d)*ss(.25,-.02,d);
    c=mix(c,ultramarine,.64*e);
    c=mix(c,china,core(d,.0053+.019*hit.w));
    float bright=ss(35.,41.,t-2.8*p.x-3.3*v.r)*ss(68.,63.,t-3.*p.x+2.2*v.g);
    vec3 echo=glass(rot(1.345)*p*.86+vec2(-1.13+.013*t+.071*hit.z,.11));
    c=mix(c,mix(alba,vec3(.26,.813,.913),ss(.364,.907,echo.b)),ss(.415,.59,bright));
    c=mix(c,rose,bright*ss(.371,.51,echo.r)*ss(.629,.48,echo.r));
    float reverse=ss(66.6,68.,t-4.1*p.x+2.*echo.g);
    vec2 ink=rot(.616)*p+vec2(.151*hit.z+.007*t,.238);
    float bleed=lum(glass(ink));
    vec3 c2=mix(night,lapis,.62*ss(.23,.68,bleed));
    c2=mix(c2,mix(ice,alba,ss(.58,.92,bleed)),ss(.36,.42,bleed));
    c2=mix(c2,rose,ss(.032,.01,abs(bleed-.346))*.89);
    c=mix(c,c2,reverse);
    vec2 oldxy=rot(-.017*t)*p*exp(-.045*t);
    vec3 old=texture(Lead,ping(.5+oldxy/sz)).rgb;
    float trail=ss(.024,-.02,welt-.021);
    float bank=p.y-.38*p.x-.33*p.x*p.x+.084*v.g;
    float wing=fract(.024*(t+3.)+.291*hit.x+bank*.46);
    float cut=ss(.139,.122,wing)*ss(.0,.016,wing);
    vec3 print1=mix(ultramarine,alba,ss(.043,.084,wing));
    print1=mix(print1,ice,ss(.085,.09,wing)*goldleaf(p));
    c=mix(c,print1,cut*ss(5.,12.,t)*ss(65.,55.,t));
    float backstroke=core(wing-.161,.0014+.006*hit.w);
    c=mix(c,mix(ice,alba,ss(.0,.544,p.x)),backstroke*ss(6.,16.,t)*ss(66.,53.,t));
    if(t<18.)c=mix(c,old,max(trail,ss(2.7,.98,t)));
    return c;
}
float contourDrop(vec2 v,float t,out float wide){
    float pinch=ss(34.,43.,t)*ss(57.,49.,t);
    float neck=min(3.95,max(.994,strand.y/max(.031,bulb.z)));
    float u=clamp(-v.y/neck,0.,1.);
    float ellipse=sqrt(max(0.,1.-sq(v.y-.032)));
    float lower=v.y<0.?sqrt(1.-u*u)*pow(max(.0,1.-u*u),(.038+.994*ss(1.,1.91,neck))):ellipse;
    float ripple=.013*sin(6.*v.y+.297*t)+.012*cos(10.*v.y-.33*t)*hit.y;
    wide=.953*lower*(.995+.069*v.y+ripple);
    if(t>34.)wide+=ss(32.,44.,t)*.015*ss(-.18,-.83,v.y)*ss(-neck,-neck+.6,v.y);
    float base=max(abs(v.x)-wide,max(v.y-1.03,-neck-v.y));
    return base;
}
vec3 refractDrop(vec3 ext,vec2 p,vec2 v,float d,float wide,float t){
    float side=clamp(v.x/max(.003,wide),-1.,1.);
    float v1=clamp(v.y,-1.,1.);
    float nz=sqrt(max(.0001,(1.-side*side)*(1.-v1*v1)));
    vec2 l=vec2(side,v1);
    float trap=1.-nz;
    float r=hit.z*.113+t*.006;
    vec2 axis=vec2(-l.x*.49,v1*.363)+vec2(.057,.0);
    vec2 body=rot(.056+t*.012-.29*bulb.w)*(axis*(1.+.5*trap)+vec2(.69-.199*r,.044*r));
    vec3 v0=glass(body);
    vec3 v2=polar(rot(-.28)*body*.87-vec2(.132,.082*hit.x));
    vec3 sky=mix(v0,v2,ss(.65,.214,v0.g)*.844);
    vec2 caustic=rot(-.096*t+.09*hit.x)*l*.749-.41;
    float k=lum(glass(caustic));
    float h=(l.y-.414*l.x-.266*l.x*l.x+.36*(k-.5)+.071*t+.39*hit.x);
    float band=fract(h*.59)-.5;
    vec3 tint1=mix(ultramarine,alba,ss(.17,.006,abs(band)));
    sky=mix(sky,tint1,.38*ss(.219,.092,abs(band))+.49*hit.y*ss(.147,.016,abs(band)));
    vec3 coast=keel(rot(-.267)*axis+.023*vec2(hit.x-8.,hit.w*.138));
    vec3 indigo=mix(night,lapis,.57*lum(v2));
    vec3 reflected=palette(lum(coast),night,lapis,vec3(.116,.651,.897),alba);
    vec3 fossil=mix(reflected,mix(rose,alba,.26),ss(.73,.83,lum(coast))*.79);
    sky=mix(sky,fossil,ss(50.,53.,t)*ss(69.,67.,t));
    float mirror=ss(66.,70.23,t);
    vec3 relief=polar(rot(1.27)*axis+vec2(.21-.087*(hit.x-9.),-.026*(t-72.)));
    vec3 nightmask=lowsea(rot(-.42)*body+.119*r);
    vec3 lit=mix(nightmask,relief,ss(.19,.28,lum(relief)));
    sky=mix(sky,lit,mirror);
    float fine=ss(.14,.031,abs(band+.12))*.307;
    vec3 inside=mix(indigo,sky,.88+.12*ss(.25,.54,nz));
    inside=mix(inside,ice,.14*ss(.39,.6,k)+fine*hit.w);
    float edge=ss(.461,.017,nz);
    float velvet=ss(.044,.012,abs(.182-trap+.26*(k-.49)));
    vec3 flare=mix(vec3(.85,.97,1.),ice,ss(.18,.78,side));
    flare=mix(flare,rose,ss(.76,.94,-side)*ss(-.33,.11,v.y));
    inside=mix(inside,flare,edge*(.54+.4*ss(.36,.87,k)));
    inside+=vec3(.39,.59,.74)*velvet*(.9-.75*nz);
    float outer=core(d,.013);
    float inner=core(d+.045+.031*k,.009+.011*hit.w)*ss(.029,.452,k);
    vec3 c=mix(ext,inside,ss(.005,-.004,d));
    c=mix(c,flare,outer);
    c=mix(c,china,inner);
    c=mix(c,mix(lapis,rose,ss(.516,.76,k)),core(d-.023,.0064)*ss(.219,.864,k));
    return c;
}
void main(){
    float t=f-10530.;
    vec2 p=(uv-.5)*sz;
    vec3 c=press(p,t);
    vec2 v=rot(-bulb.w)*(p-bulb.xy)/max(.001,bulb.z);
    v.x/=strand.x;
    v.y*=mix(1.,.067,ss(91.,105.,t));
    float w;
    float d=contourDrop(v,t,w);
    c=refractDrop(c,p,v,d,w,t);
    // Light struck on the lower rim carries the last image of the same eyelash.
    if(t<19.){
        float g=ss(0.,16.,t);
        vec2 eye=p+vec2(.03*g,(.943+.16*p.x)*g);
        vec4 a=plate(Lid,eye/sz+.5);
        float f0=lum(textureLod(Lead,.5+eye/sz,log2(W/35.)).rgb);
        vec3 col=mix(a.rgb,a.a*mix(blue,night,.55+.37*sin(9.*eye.y+11.*eye.x)),ss(.43,.68,f0)*ss(.16,.69,lum(a.rgb)/max(.001,a.a)));
        c=over(c,vec4(col,a.a));
    }
    pixel=vec4(paper(c),1.);
}
