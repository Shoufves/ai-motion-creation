// Radial height and unwrapped abscissa along the underside of a sphere.
vec2 canopy(float dx, float dy, float radius) {
    vec2 centre=vec2(dx,radius+dy);
    return vec2(radius*atan(centre.x,centre.y),length(centre)-radius);
}

float lipLine(float d, float w) {
    float aa=clamp(.65*fwidth(d),.0007,.005);
    return ss(w+aa,w-aa,abs(d));
}

// Refracted skyline: one pass per shell. Its tangent rotates towards the
// observer as the observer passes under each narrower radius.
vec3 skyline(vec3 backdrop, sampler2D townArt, vec2 arc, float below,
             float height, float offset, float focal, float left,
             float phase, float layer, float strength) {
    float u=arc.x+offset;
    float d=-arc.y;
    float deep=ss(.01,.7,layer);
    float az=atan(u*focal);
    float profile=(.84+.14*cos(az*2.5))*(1.+.11*sin(az*7.+phase));
    float disp=.018*sin(az*6.-.7*phase)+.007*sin(13.*az+.34*phase);
    float shift=d/height/profile+disp;
    vec2 q=vec2(left+az*.303*(layer<.55?-1.:1.),.816-shift);
    q.x+=.041*shift*sin(az*1.7)-.014*shift*layer;
    vec4 district=texture(townArt,clamp(q,.002,.998));
    float mask=ss(.0,.049,q.x)*ss(1.,.94,q.x)*ss(.0,.097,q.y);
    float coverage=mask*ss(.0,.089,below)*district.a*strength;
    vec4 dye=texture(filament,q*vec2(2.1,3.6)+vec2(.011*phase,.03));
    float tint=district.g*.73+district.r*.17+.14*dye.g;
    vec3 glass=lith(tint,ink,Prussian,mix(azure,dusk,.72),pale);
    float glint=ss(.22,.0,abs(sin(4.63*az-.87*phase+layer)-.16));
    glass+=vec3(.21,.26,.31)*glint*ss(.25,.9,tint);
    glass=mix(glass,backdrop,.18+.17*ss(.17,.57,shift));
    // Fade intervening walls into the atmospheric blue but retain their lights.
    glass=mix(glass,mix(Prussian,dusk,.22+.54*tint),.44*(1.-deep));
    return mix(backdrop,glass,coverage);
}

// A hollow ceramic rim. The dark intrados is visible between the shell and
// the city. Displaced caustic and tiny angular gaps reveal their separation.
vec3 ceramic(vec3 c, sampler2D grainArt, vec2 arc, float drift,
             float breadth, float shine, float mark) {
    float u=arc.x+drift;
    float d=arc.y;
    float v=d/breadth;
    float gap=abs(fract(.82*u+.24)-.5);
    float joint=ss(.072,.012,gap);
    vec2 uv=vec2(.52+.28*atan(.99*u),.29+.203*v+.038*sin(u*3.21));
    float g=texture(grainArt,clamp(uv,.002,.998)).g;
    vec3 shell=lith(.11+.64*g+.22*mark,ink,Prussian,dusk,fog);
    shell=mix(shell,mix(dusk,milk,ss(-.8,.8,sin(.64+u*2.5))),.44);
    shell*=.57+.43*ss(.12,.75,v);
    float rimLight=ss(.08,.32,v)*ss(.88,.48,v);
    shell=mix(shell,dusk,.48*rimLight);
    shell=mix(shell,ink,.67*joint);
    c=mix(c,shell,ss(-.003,.002,d));
    c=mix(c,ink,.79*lipLine(d-.18*breadth,.002));
    c=mix(c,pale,.76*lipLine(d-.24*breadth,.0016)*(1.-joint));
    c=mix(c,ice,.88*lipLine(d,.0034));
    c+=vec3(.043,.16,.24)*exp(-43.*abs(d))*(.44+.86*shine);
    return c;
}
