#version 330
//common
in vec3 W,normal;
in vec4 detail,crest;
uniform float unfold;
out vec4 color;
void main(){
    float s=crest.x, lip=crest.y, amp=crest.z;
    float x=detail.x;
    float lean=.046*s*s*crest.w;
    vec4 wash=texture(foil,vec2(x*1.17+lean,s*.52-f*.013));
    vec4 scum=texture(foil,vec2(x*3.6+lean+.011*wash.g,s*1.22+f*.019));
    float stroke=.53*wash.g+.32*scum.b+.36*wash.r;
    float right=ramp(-.05,.05,W.x);
    vec3 hue=mix(mix(cold,mint,.46),mix(rose,berry,.23),right);
    if(phase==3)hue=mix(hue,sky,.42);
    if(phase==2)hue=mix(hue,berry,.35);
    vec3 body=mix(ink,hue,ramp(.18,.79,s+.27*stroke));
    float curl=s+.16*(stroke-.56)+.082*scum.g+.05*crest.w;
    vec3 transmitted=mix(steel,pearl,ramp(.24,.8,stroke+.33*scum.a));
    body=mix(transmitted,body,ramp(.42,.78,curl));
    body=mix(body,night,.41*abs(crest.w)*ramp(.43,.93,s));
    body=mix(body,white,.46*ramp(.53,.96,stroke));
    float under=ramp(.77,.85,curl)*ramp(.985,.889,curl);
    body=mix(body,deep,under*(.43+.27*amp));
    float foam=ramp(.89,.965,curl+.048*scum.b);
    float broken=ramp(.42,.73,stroke+.19*scum.g);
    vec3 front=mix(mix(pearl,hue,.34),white,ramp(.22,.68,lip)+broken*.25);
    body=mix(body,front,max(foam*(.35+.65*broken),ramp(.17,.53,lip)));
    body=mix(body,ink,ramp(.72,.99,lip)*(.81-.48*broken));
    body=mix(body,white,ramp(.935,.991,lip+.103*scum.g));
    color=vec4(clamp(body,0.,1.),ramp(.09,.59,s)*unfold);
}
