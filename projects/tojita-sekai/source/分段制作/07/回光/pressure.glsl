// Failure of a single recess of the emulsion. The pictorial colour separates
// at the veins; the rest of the visual field keeps moving.
if(f>8967.0&&f<8991.){
    float breather=smoothstep(8967.,8973.,f)*(1.-smoothstep(8983.,8991.,f));
    float impulse=exp(-abs(f-8971.)*.6)+.85*exp(-abs(f-8977.5)*1.24)+.73*exp(-abs(f-8982.3)*1.01);
    vec2 loc=(uv-vec2(.76,.33))*vec2(1.778,1.);
    float scan=loc.y+.21*loc.x;
    float fault=.014*sin(42.*scan+.37*f)+.045*sign(scan+.042)*exp(-abs(scan)*7.);
    vec2 mark=loc+vec2(fault,.6*fault)*(.82+.4*impulse);
    float squeeze=1.+.9*exp(-abs(scan+.067)*17.);
    vec2 film=mark*vec2(.965,1.15*squeeze)+.5;
    vec3 relief=texture(floret,film).rgb;
    float vis=step(.5,relief.g)*smoothstep(.0,.052,min(min(film.x,film.y),1.-max(film.x,film.y)));
    float mask=smoothstep(.0,.14,breather*.49+.082*impulse-length(loc)-.06*(1.-relief.b));
    float line=abs(scan-.032*sin(13.*loc.x));
    float raised=1.-smoothstep(.057,.183,line);
    float hatch=length(fract(vec2(260.*mark.x+73.*mark.y,mark.y*245.)+.12)-.5);
    vec3 fibre=texture(pic,uv+vec2(fault*2.2,scan*.38)*breather).rgb;
    vec3 shadow=mix(vec3(.014,.071,.239),vec3(.89,.975,.97),relief.r);
    vec3 red=vec3(1.,.055,.34);
    vec3 cyan=vec3(.0,.91,.83);
    float plate=texture(floret,film+vec2(.016,-.025)*(.43+impulse)).r;
    shadow=mix(shadow,scan>0.?red:cyan,max(.0,plate-relief.r)*.97);
    shadow=mix(shadow,fibre,.24+.29*(1.-raised));
    shadow*=1.-.23*step(hatch,.216)*step(.045,line);
    c=mix(c,shadow,vis*mask*.98);
    c=mix(c,red,mask*vis*step(.03,line)*step(line,.038)*(.5+.5*impulse));
    c=mix(c,fibre,mask*vis*step(line,.029));
}
