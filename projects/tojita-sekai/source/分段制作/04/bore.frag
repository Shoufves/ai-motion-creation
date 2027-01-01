#version 330
//common
uniform sampler2D etch,sea;
in vec3 xyz,flow;
in vec2 local;
in float coam,stream;
out vec4 color;
const vec3 white=vec3(.971,1.,1.);
const vec3 cobalt=vec3(.027,.117,.635);
const vec3 night=vec3(.014,.058,.225);
const vec3 abyss=vec3(.008,.045,.148);
const vec3 mint=vec3(.219,.994,.802);
const vec3 hot=vec3(.998,.145,.487);
const vec3 pale=vec3(.714,.939,1.);
const vec3 teal=vec3(.006,.679,.728);
const vec3 seaBlue=vec3(.045,.375,.964);
float band(float d,float w){return 1.-smoothstep(w,w+max(fwidth(d),.00041),abs(d));}
float sheen(float h,float x){return S(x-.043,x,h)*(1.-S(x,x+.056,h));}
vec3 wood(float h, vec3 value){
    float v=value.b*.58+value.g*.46;
    vec3 dark=mix(abyss,cobalt,S(.13,.64,v));
    vec3 light=mix(seaBlue,white,S(.6,.88,v));
    return mix(dark,light,S(.52,.67,v));
}
vec3 face(){
    float u=flow.x,v=flow.y,z=flow.z;
    if(edition==1||edition==3)return u<.239&&u>.079&&v>.18?hot:white;
    vec2 uv=vec2(u,(atan(v,z)/PI)*.5);
    vec4 brush=texture(foil,uv);
    float l=v+.12*pow(u,2.)+.065*brush.g;
    vec3 c=mix(vec3(.43,.62,.945),white,S(-.9,.19,v+.37*z));
    c+=.069*(brush.r-.2);
    float h=.68-.26*u;
    if(v>h-.17)c=night;
    if(v>h-.119){
        float spec=sin(u*6.9+f*.21)+.6*brush.r;
        c=mix(vec3(.032,.161,.561),vec3(.155,.683,.91),S(-.48,1.,spec+.92*v));
        if(u>.28&&v<h+.1+.18*sin(PI*u))c=mix(night,c,.24);
        if(u>.345&&u<.889&&v>.85)c=vec3(.61,.91,1.);
        if(v>.94)c=mix(pale,white,brush.g);
    }
    if(v>.38&&u>.084+.098*v&&u<.166+.098*v)c=mix(vec3(.81,.025,.32),vec3(1.,.301,.62),l*.7+.34*brush.r);
    c=mix(c,white,.86*band(v-h+.07,.009));
    c=mix(c,night,.62*band(v+.61+.08*cos(u*4.),.016));
    if(v<-.85)c=mix(cobalt,c,.64+.19*brush.g);
    if(u>.85)c=mix(white,c,.44);
    return c;
}

void main(){
    vec3 result;
    if(part==1){color=vec4(face(),1.);return;}
    if(part==2){
        float t=local.x;
        float d=abs(local.y-.5)*2.;
        if(d>1.-t+.076*sin(113.*t+f*.35))discard;
        color=vec4(mix(white,vec3(.306,.961,1.),d),1.);return;
    }
    if(part==3){
        if(xyz.x<0.||flow.y>.507)discard;
        color=vec4(flow.z>.13?white:mint,1.);
        return;
    }
    float aft=xyz.x;
    float x=flow.x,z=xyz.z;
    float v=flow.y,sg=flow.z;
    float fall=local.y;
    float edge=coam*stream;
    vec2 tc=vec2(x*.046+.032*z+.008*xyz.y,z*.054-.008*x+.03*xyz.y*sg);
    vec4 ink=texture(foil,tc);
    vec4 r=texture(foil,tc*vec2(.29,.88)+vec2(.31,.043));
    vec4 s=texture(foil,tc*vec2(3.98,2.71)+r.w*.025);
    float pit=S(.46,.22,v)*stream;
    float p=S(.018,1.,stream);
    float bead=sin(5.78*x+z*8.71+ink.b*4.);
    vec3 normal=normalize(cross(dFdx(xyz),dFdy(xyz)));
    float high=dot(normal,vec3(-.15,.78,-.51));
    float sky=S(-.11,.92,high);
    vec4 dap=texture(foil,vec2(.196*x+.056*z,-.071*x+.113*z+.132*xyz.y*sg));
    vec4 cap=texture(foil,vec2(-.047*z-.111*xyz.y,.073*x+.077*z+.046*xyz.y));
    float wet=.31*r.b+.24*s.a+.32*ink.r+.13*dap.b;
    float swell=wet+.1*S(.2,.9,r.a)+.06*ink.r-.054;
    float aw=(v-.46);
    vec4 curl=texture(foil,vec2(.134*x+.438*sg,.517*v+.08*ink.a+z*.18));
    float splash=S(.47,.78,.54*curl.b+.32*ink.b+.32*curl.g);
    float wash=coam+(.34*curl.b+.19*s.g+.48*ink.b-.35)*S(.1,.8,coam);
    float glint=S(.59,.71,ink.r+.111*ink.a-.018*s.b);
    vec3 air=mix(vec3(.63,.874,1.),vec3(.922,.869,1.),r.r);
    vec3 ocean=mix(mix(night,cobalt,.75),seaBlue,S(.32,.653,swell));
    ocean=mix(ocean,mix(teal,vec3(.314,.834,1.),r.b),S(.57,.799,swell));
    ocean=mix(ocean,pale,glint*.44+.072*r.b);
    ocean=mix(ocean,white,S(.816,.96,.52*ink.r+.36*cap.g+.23*s.r+.08*sky));
    ocean=mix(ocean,vec3(.14,.358,.76),.22*S(.15,.87,cap.b));
    ocean+=.076*dap.r-.016;
    float haze=S(6.,38.,1./gl_FragCoord.w);
    vec3 deep=mix(vec3(.012,.045,.215),cobalt,S(.46,.81,ink.g));
    float ride=.23*(curl.g-.47)+.12*(ink.g-.52)+.18*(s.a-.37)+.037*bead+.09*(dap.r-.46);
    float curtain=v+.142*ride+.013*(ink.a-.5);
    vec3 wall=mix(abyss,vec3(.021,.175,.565),S(.06,.29,curtain));
    wall=mix(wall,mix(vec3(.023,.39,.823),vec3(.012,.833,.749),.53+.31*sg),S(.19,.485,curtain));
    wall=mix(wall,mint,S(.333,.553,curtain));
    wall*=.62+.39*sky+.23*curl.a;
    vec2 strip=vec2(.042*x,.032*x+.634*v+.036*(curl.a-.5));
    vec4 fibre=texture(foil,strip);
    float chine=(fibre.g+.1*ink.a);
    float shadow=(.46-.035*r.g-v);
    float spray=S(.76,.93,chine+.3*edge);
    wall+=.24*pow(fibre.r,2.)*vec3(.22,.84,1.);
    wall=mix(wall,vec3(.309,.673,1.),spray*.48);
    wall=mix(wall,deep,.88*S(.32,.09,curtain));
    float registration=abs(v-.247-.014*fibre.g-.023*r.a);
    wall=mix(wall,mix(vec3(.31,.147,.832),hot,S(.36,.93,ink.r)),band(registration,.006)*S(.44,.76,ink.g+fibre.a*.35));
    vec3 c=mix(ocean,wall,S(.48,.35,v)*p);
    float ice=cap.g*.6+.4*dap.r+.36*ink.b+.12*s.g;
    vec3 backwall=mix(vec3(.04,.14,.49),vec3(.023,.765,.863),S(.45,.98,ice));
    backwall=mix(backwall,white,S(.97,1.21,ice));
    c=mix(c,backwall,S(.42,.49,v)*S(.73,.59,v)*p);
    c=mix(c,vec3(.09,.624,.924),S(.32,.66,coam)*.39*p);
    float shade=S(.46,.5,v)*S(.74,.49,v)*p;
    c=mix(c,c*.58+.075*mint,shade);
    float froth=wash+ride+.42*(dap.b-.5)+.14*(cap.g-.5);
    float lace=S(.71,1.13,froth)*p;
    c=mix(c,vec3(.38,.922,.942),.84*lace);
    c=mix(c,white,S(.97,1.16,froth)*p);
    c=mix(c,pale,S(.36,.57,coam)*S(.9,1.15,ice)*p);
    c=mix(c,white,p*S(.49,.84,coam)*splash);
    c=mix(c,pale,S(.57,.86,coam)*S(.2,.55,chine)*p*.32);
    c=mix(c,mix(white,mint,splash),S(.78,.96,s.g+.24*fibre.r)*S(.9,.39,v)*p);
    c=mix(c,white,.85*S(.029,.004,abs(v-.465-.016*ride))*S(.5,1.,stream));
    // Shadow rolls over the undivided water before pressure makes an opening.
    float keystone=abs(z-.067+.03*ink.a);
    float contact=S(-.64,-.28,aft/glide.x)*S(.71,.13,aft/glide.x)*S(glide.x*.29,.0,keystone);
    c=mix(c,night,.79*contact);
    c+=.026*(s.a-.5);
    if(edition==1||edition==3){
        float tone=froth+.19*ink.g;
        vec3 back=mix(cobalt,vec3(.041,.326,.938),S(.32,.44,ink.g));
        if(edition==3)back=mix(vec3(.931,.997,1.),vec3(.528,.962,.911),S(.38,.78,ink.r));
        c=mix(back,night,S(.36,.322,curtain)*p);
        c=mix(c,sg>0.?mint:hot,S(.27,.31,curtain)*S(.56,.48,v)*p);
        if(edition==3)c=mix(c,vec3(.063,.287,.951),S(.37,.48,curtain)*S(.68,.51,v)*p);
        c=mix(c,white,S(.95,1.,tone)*p);
        if(edition==3)c=mix(c,night,p*S(.98,1.03,tone)*S(.51,.6,ink.r));
        c=mix(c,mix(hot,white,S(.31,.71,ink.a)),S(.04,.005,registration)*S(.61,.78,fibre.g+.2)*p);
        c=mix(c,night,contact);
    }
    if(edition==2){
        c=mix(c,mix(night,teal,S(.17,.86,ice)),.75);
        c=mix(c,vec3(.514,.051,.49),S(.32,.0,v)*.48);
        c=mix(c,mint,S(.79,1.,froth)*p);
        c=mix(c,white,S(.94,1.11,froth)*p);
        c=mix(c,pale,S(.86,.97,cap.r+.24*s.g));
    }
    if (edition==0 || edition==2)c=mix(c,air,haze*.92);
    color=vec4(c,1.);
}
