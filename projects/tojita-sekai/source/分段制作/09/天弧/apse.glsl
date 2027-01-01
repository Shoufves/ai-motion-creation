// The parapet follows the top of the main eyelash, not its bounding box or a circle.
vec4 citadel(vec2 u){
    float x=u.x-.5;
    float hinge=((((-1.2321*x+.4326)*x-1.0876)*x-.17518)*x+.5693);
    float rise=(u.y-hinge);
    float tip=ss(.455,.274,abs(x+.013));
    float s=x*1.19;
    float base=.66417-.22622*s*s-.00337*s;
    vec4 roofs=plate(Spindle,vec2(.5+s,base+(rise-.024)/(.055+.62*tip)))*ss(.0,.15,tip);
    vec4 spine=texture(Lid,u);
    float light=ss(.112,.84,lum(roofs.rgb)/max(roofs.a,.005));
    vec3 shade=palette(light,night,vec3(.013,.23,.66),vec3(.625,.923,.99),china);
    vec3 face=mix(roofs.rgb,shade*roofs.a,.61);
    float ring=ss(.05,.0,abs(x+.195-era*1.05));
    face+=vec3(.46,.225,.062)*roofs.a*ring;
    float thin=ss(.095,.014,abs(rise));
    vec3 brim=mix(ice,china,thin);
    vec3 edge=mix(spine.rgb,spine.a*brim,.31);
    return vec4(face*(1.-spine.a)+edge,roofs.a*(1.-spine.a)+spine.a);
}
