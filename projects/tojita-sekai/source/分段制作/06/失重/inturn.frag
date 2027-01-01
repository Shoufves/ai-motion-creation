#version 330
//sky05
//paper
uniform vec4 motion,focus;
uniform sampler2D cap,fine,engraved,dust,face;
in vec2 screen;
out vec4 color;

void main(){
    float a=motion.x, b=motion.y, note=motion.z, t=motion.w;
    vec2 p=rot(-focus.w)*(screen-focus.xy);
    float x=p.x,y=p.y;
    float fold=.92-.64*b+.173*a;
    float k=x-fold;
    float bend=.108*k*k;
    float under=y+.076*k*k-.076*fold*fold;
    float upper=y+.148*k*k-focus.z+.055*fold*fold;
    vec2 tc=vec2(.33+.196*x+.081*t,.45-y*.38);
    vec4 grain=texture(paint,tc*2.72);
    vec4 thread=texture(filament,tc*1.82);
    float mark=.57*grain.r+.3*thread.b+.13*thread.g;
    vec3 field=deepPrint(p,.16*t,-.23);
    vec3 i=mix(vec3(.007,.032,.16),vec3(.043,.211,.59),ss(-.2,1.,y));
    i+=vec3(.04,.065,.12)*(mark-.42);
    i=mix(i,field,.14);
    vec2 cloudUV=vec2(.48+.183*x-.072*b,.453-.287*y-.116*a);
    vec3 lightwell=texture(cloud,clamp(cloudUV,.001,.999)).rgb;
    vec3 cloudwhite=lith(lightwell.g+.085*mark,Prussian,dusk,fog,ice);
    cloudwhite=mix(cloudwhite,lightroom(tc),ss(.88,.992,cloudUV.y));
    cloudwhite=mix(cloudwhite,vec3(.033,.078,.309),.94*ss(-.33,.008,under));
    // The false vault rolls away from the edge nearest the camera.
    vec3 c=mix(i,cloudwhite,ss(.007,-.014,under));
    vec4 bank=texture(dust,vec2(.27+.255*x+.31*b,-.27-.887*under+.194*t));
    c=mix(c,mix(dusk,milk,bank.r),bank.a*ss(-.14,-.45,under));
    float st=.58+.19*atan((x-.25)*1.12)-.18*a-.15*note;
    float span=1.05-.35*b+.047*k*k;
    vec2 town=vec2(st,.82+upper/span);
    vec4 detail=texture(cap,clamp(town,.001,.999));
    vec3 silica=mix(vec3(.21,.41,.88),ice,detail.r*.95);
    c=mix(c,silica,detail.a*ss(.002,.052,st)*ss(.967,.909,st)*ss(-.08,.014,under)*ss(.16,.0,upper));
    // Glazing and dark channels on the large underside.
    vec2 paperUV=vec2(.55+.31*atan((x-.33)*.94)-.16*a-.082*note,.36-upper*.64);
    vec3 grey=texture(engraved,clamp(paperUV,.002,.998)).rgb;
    float key=ss(-.09,.38,upper);
    vec3 inside=lith(grey.g+.09*(mark-.36),vec3(.016,.052,.31),Prussian,vec3(.23,.49,.87),fog);
    inside=mix(inside,vec3(.1,.28,.73),ss(.53,.98,upper)*.76);
    inside+=vec3(.45,.54,.47)*exp(-upper*upper*683.);
    c=mix(c,inside,ss(-.002,.002,upper));
    float fade=exp(-abs(upper)*16.);
    c+=vec3(.09,.41,.5)*fade;
    c=mix(c,ice,ss(.006,.001,abs(upper)));
    // On the second, nearer tier, the ends of a white arcade pick up the plucked line.
    float edge=upper-.05-.077*sq(k-.61)+.066*note;
    float scale=.64+.292*sq(k-.39)+.25*a;
    vec2 stone=vec2(.71+.32*atan((x-1.23)*1.181)-.1*a-.29*t-.048*note,.82+edge/scale);
    vec4 pier=texture(fine,clamp(stone,.001,.999));
    float seal=ss(.0,.022,stone.x)*ss(.998,.971,stone.x)*ss(.0,.07,stone.y);
    float back=ss(.04,.61,abs(stone.x-.27-.32*note));
    vec3 arch=lith(.12+.76*pier.r+.071*mark-.29*back,Prussian,dusk,fog,ice);
    float baseLight=ss(.008,.163,under+.08*abs(x));
    c=mix(c,arch,pier.a*seal*ss(.04,.015,edge)*baseLight);
    // Rolled porcelain lip with a much faster oblique return towards the upper right.
    float cut=x-3.23+1.42*a+1.376*b+.143*note;
    float backset=.54*cut*cut-.117;
    float high=edge-.12-max(.0,-cut)*backset;
    float hard=ss(-.003,.002,high);
    vec2 m=vec2(.91-.55*high,.31+.25*atan(cut*1.41)-.16*t);
    vec3 tooth=texture(face,clamp(m,.001,.999)).rgb;
    vec3 porcelain=lith(tooth.g+.061*mark,ink,Prussian,fog,ice);
    porcelain=mix(porcelain,lightroom(m),ss(.431,.64,high));
    c=mix(c,porcelain,hard);
    c=mix(c,ice,ss(.009,.002,abs(high)));
    float white=ss(.012,.001,abs(under));
    c=mix(c,vec3(.981,.83,1.),white);
    c+=vec3(.23,.044,.089)*exp(-abs(under)*19.);
    c+=vec3(.23,.35,.42)*exp(-length(p*vec2(.57,1.))*6.);
    c=core(p,c,.122+.026*a-.041*b,-.052,.33);
    color=vec4(c,1.);
}
