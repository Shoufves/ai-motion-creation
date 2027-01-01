#version 330
//common
in vec3 W,normal;
in vec4 detail,scaleInfo;
uniform float unfold;
out vec4 color;
void main(){
    float u=scaleInfo.x, v=scaleInfo.y, response=scaleInfo.z;
    float edge=min(u,1.-u);
    float right=step(0.,scaleInfo.w);
    float x=detail.x;
    vec4 dye=texture(foil,vec2(x*1.2+v*.04,v*.6-f*.013));
    vec4 cuttings=texture(foil,vec2(x*2.+v*.02,v*1.45+f*.023));
    float vein=dye.g*.57+cuttings.b*.33+.25*dye.r;
    vec3 deep=mix(ink,night,.63);
    vec3 hue=mix(mix(cold,mint,.45),mix(rose,berry,.25),right);
    if(phase==1)deep=mix(steel,ink,.42);
    if(phase==2)deep=mix(berry,ink,.55);
    if(phase==3)hue=mix(hue,sky,.53);
    float y=v+.052*(vein-.51)+.021*(u-.5);
    vec3 paint=mix(deep,hue,ramp(.47,.95,y+.19*vein));
    vec3 spray=mix(steel,pearl,ramp(.24,.8,vein+.33*cuttings.a));
    spray=mix(spray,white,ramp(.57,.81,vein+.16*cuttings.a));
    if(phase==1)spray=mix(ink,cold,spray.r);
    if(phase==2)spray=mix(berry,white,spray.b);
    paint=mix(spray,paint,ramp(.43,.86,y+.12*cuttings.r));
    paint=mix(paint,white,.61*ramp(.57,.83,vein)*v);
    paint=mix(paint,pearl,.53*ramp(.16,.0,edge)*ramp(.16,.74,v));
    float lines=abs(fract(y*6.)-.5);
    paint=mix(paint,deep,.49*ramp(.45,.49,lines)*ramp(.21,.49,y));
    paint=mix(paint,white,ramp(.857,.881,y));
    paint=mix(paint,deep,ramp(.9,.912,y));
    paint=mix(paint,hue,ramp(.931,.945,y));
    paint=mix(paint,white,ramp(.963,.984,y));
    if(v>.898&&v<.921)discard;
    color=vec4(paint,ramp(.15,.68,v)*.96*unfold);
}
