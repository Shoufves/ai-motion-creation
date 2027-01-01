#version 330
//sky05
//paper
in vec2 screen;
uniform vec4 motion,focus,breath;
uniform sampler2D engraved,cap,inner,dust,face,farwall;
out vec4 color;
void main(){
    float advance=motion.x, veil=motion.y, cinch=motion.z, kick=motion.w;
    float rim=breath.x,t=breath.y, hammer=breath.z, stop=breath.w;
    float gap=focus.z;
    vec2 p=rot(-focus.w)*(screen-focus.xy);
    float reach=1.78+.32*rim-.36*t-.225*cinch-.276*kick-.319*stop;
    float center=.084+.102*rim-.082*t-.075*cinch-.018*kick-.009*stop;
    float col=p.x/reach;
    float arch=p.y+center*p.x*p.x;
    float up=arch-gap*(1.-sq(col))*(1.+.084*col);
    float low=arch+gap*(.62+.35*cinch)*(1.-sq(col))*(1.-.084*col);
    float opening=ss(-.002,.002,low)*ss(.002,-.002,up);
    vec2 line=vec2(.45+.19*p.x+.04*advance,.423-.327*p.y);
    vec4 paint0=texture(paint,line*2.4);
    vec4 foil0=texture(foil,line*1.731);
    float fiber=.38*foil0.g+.49*paint0.r+.13*paint0.a;
    float far=ss(.11,.98,veil);
    // Clear space is seen through the crease; tall spires occupy the painted skin, not the void.
    vec3 well=mix(vec3(.052,.15,.48),vec3(.007,.021,.133),ss(.05,.98,veil));
    well+=vec3(.051,.184,.435)*exp(-abs(arch)/(.046+.193*gap));
    well+=vec3(.12,.16,.29)*exp(-length(p*vec2(.48,1.47))*2.76);
    vec4 cloudlet=texture(dust,vec2(.483+.225*p.x-.072*advance,-.01-.721*arch+.21*advance));
    well=mix(well,mix(vec3(.12,.19,.57),vec3(.75,.872,.985),cloudlet.g),cloudlet.a*(1.-far)*.71);
    vec2 place=vec2(.527+.15*atan(p.x*.98)-.232*advance,.836+up/(.436+.408*sin(advance*2.5)));
    vec4 town=texture(cap,clamp(place,.001,.999));
    float tmask=town.a*ss(.001,.033,place.y)*ss(.035,.117,gap)*ss(.038,.209,low);
    well=mix(well,mix(vec3(.021,.086,.334),fog,ss(.04,.895,town.g)),tmask*(1.-far));
    vec3 c=well;
    // Two different surfaces slide against one another, with a common central crease.
    float side=step(0.,arch);
    float dist=mix(-low,up,side);
    float across=(side-.5)*2.;
    vec2 st=vec2(.48+.266*atan(p.x*(.78+.38*side)+.39-across*advance*1.03),.67-.74*abs(dist));
    vec4 valley=texture(inner,clamp(st,.001,.999));
    vec3 copperplate=texture(engraved,vec2(st.x,clamp(.03+.84*(1.-st.y),.001,.999))).rgb;
    float mass=mix(valley.g,copperplate.g,side);
    float grazing=ss(.0,.52,abs(dist));
    vec3 rock=lith(.11+.81*mass+.045*fiber,vec3(.008,.037,.148),vec3(.039,.192,.591),vec3(.346,.549,.978),fog);
    float indent=dist-.098+.046*p.x*across-.074*sq(p.x-.15);
    vec2 inside=vec2(.978-.72*abs(indent),.53+.266*atan(p.x*1.34-.43*across+advance*across*.7));
    vec4 per=texture(face,clamp(inside,.002,.998));
    vec3 wall=lith(.15+.81*per.g+.069*fiber,ink,blue,vec3(.397,.68,.95),ice);
    wall=mix(wall,lightroom(inside),ss(.46,.77,indent));
    rock=mix(rock,wall,ss(-.002,.002,indent));
    rock=mix(rock,milk,ss(.009,.0,abs(indent)));
    if(side<.5){
        // The lower half is the back of the painted sky. Only the upper rim exposes plumbing.
        vec2 pu=vec2(.44+.253*atan(p.x*1.19-.42+2.3*advance),.39+.21*dist);
        float white=texture(farwall,pu).r;
        vec3 roll=lith(white*.28+fiber*.154+.025,ink,Prussian,dusk,fog);
        float ledge=dist-.069-.19*sq(p.x-.11)+.135*t;
        vec2 ca=vec2(.436+.288*atan((p.x-.38)*1.267+1.43*advance),.013+.792*ledge);
        float cityg=texture(inner,clamp(ca,.002,.994)).g;
        vec3 cliff=lith(.018+.878*cityg+.113*fiber,vec3(.013,.063,.283),Prussian,fog,ice);
        vec3 sil=texture(cloud,vec2(.54+.238*atan(p.x+.59*advance),.24+.538*atan(dist*1.26))).rgb;
        vec3 cumulus=lith(.873*sil.r+.086*fiber,Prussian,dusk,fog,ice);
        vec3 move=mix(cliff,cumulus,ss(.06,.72,ledge)*.91);
        rock=mix(roll,move,ss(.0,.006,ledge));
        rock=mix(rock,vec3(.86,.952,.99),ss(.01,.002,abs(ledge)));
        float cr=dist-.642+.249*advance-.225*p.x-.12*sq(p.x);
        vec2 strut=vec2(.42+.31*atan(p.x+.15+1.27*advance),.47+.51*atan(cr*1.64));
        float tonal=texture(engraved,strut).r;
        vec3 lower=lith(.592*tonal+.181*fiber+.05,ink,Prussian,dusk,milk);
        lower=mix(lower,cumulus,.37*ss(.012,.25,cr));
        lower=mix(lower,lightroom(strut),.95*ss(.73,.15,cr));
        lower+=vec3(.079,-.078,-.037)*exp(-abs(cr-.038)*56.);
        rock=mix(rock,lower,ss(-.002,.002,cr));
        rock=mix(rock,milk,ss(.014,.006,abs(cr)));
    }
    float night=ss(.12,.96,veil+.113*grazing-.026*fiber);
    vec3 enamel=mix(vec3(.008,.029,.153),vec3(.0018,.005,.042),ss(.0,.89,abs(arch)+.13*abs(col)));
    enamel+=vec3(.019,.067,.158)*ss(.39,.0,abs(arch))*(.53+.47*fiber);
    vec3 plate=mix(rock,enamel,night);
    float away=ss(.018,.23,gap);
    c=mix(plate,well,opening);
    float lens=ss(1.01,.68,abs(col));
    float glow=(exp(-abs(up)*43.)+exp(-abs(low)*52.))*lens;
    c+=vec3(.085,.207,.51)*glow;
    float lip=ss(.0065,.0003,abs(up))*ss(1.012,.77,abs(col));
    float edge=ss(.0043,.0003,abs(low))*ss(1.023,.89,abs(col));
    c=mix(c,mix(ice,pale,.41*hammer),lip);
    c=mix(c,mix(ice,vec3(.98,.439,.703),.66*ss(.14,.012,abs(col+.76-.57*stop))),edge);
    c+=vec3(.27,.379,.49)*exp(-abs(arch)*304.-2.24*abs(col))*ss(.25,.037,gap);
    c+=vec3(.089,.22,.64)*exp(-length(p*vec2(.51,1.78))*6.97);
    c+=vec3(.036,.039,.069)*(fiber-.39)*(1.-.82*night);
    float size=.117-.021*hammer-.017*cinch-.011*kick-.017*stop;
    c=core(p,c,size,-.05+.05*t,.28);
    color=vec4(c,1.);
}
