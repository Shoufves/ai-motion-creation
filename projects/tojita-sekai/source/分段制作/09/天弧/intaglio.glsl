// The screens are attached to their carrier. Resolve the dots into solid ink at distance.
float mezz(vec2 point,float amount){
    vec2 t=rot(.392699)*point;
    vec2 step2=vec2(length(dFdx(t)),length(dFdy(t)));
    float footprint=max(step2.x,step2.y);
    float r=length(fract(t)-.5);
    float w=.063+min(.26,.58*footprint);
    return mix(ss(amount+w,amount-w,r),min(1.,amount*amount*3.14159),ss(.29,.62,footprint));
}
vec3 palette(float v,vec3 p0,vec3 p1,vec3 p2,vec3 p3){
    return mix(mix(p0,p1,ss(.13,.46,v)),mix(p2,p3,ss(.75,.94,v)),ss(.49,.62,v));
}
const vec3 china=vec3(.945,1.,.982),lapis=vec3(.028,.12,.43),jade=vec3(.046,.84,.75);
vec3 billow(vec2 q,vec2 track,float value){
    float dotter=mezz(track,clamp(.56-.36*value,.18,.47));
    float lum1=value-.126*dotter;
    vec3 c=palette(lum1,vec3(.012,.061,.247),vec3(.013,.278,.72),vec3(.11,.906,.876),china);
    c=mix(c,vec3(.035,.188,.62),dotter*.56*ss(.81,.55,value));
    return c;
}
vec3 lineprint(vec3 q,float dim){
    float y=dot(q,vec3(.5,.38,.12));
    return palette(y,vec3(.012,.065,.18),vec3(.005,.264,.385),
                   mix(jade,vec3(.71,.973,.94),dim),china);
}
