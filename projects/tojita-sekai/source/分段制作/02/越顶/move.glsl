// Common camera move for the printed sky, porcelain vane and original painted cel.
// The carriage crosses the line of sight between the hand and the further pivot.
float glide(float a,float b,float t){return smoothstep(a,b,t);}
void framing(float t,inout vec2 axle,inout float sz,inout float roll,out vec2 offset){
    float pan=glide(1833.,1867.,t);
    float loose=1.-pan;
    float descent=glide(1807.,1835.,t);
    float arc=glide(1811.,1844.,t);
    vec2 landing=vec2(944.-56.*arc,-468.+947.*descent+35.*arc);
    float coast=glide(1828.,1872.,t);
    axle=mix(landing,axle,pan);
    roll+=(-.085-.078*(1.-arc))*(1.-coast);
    sz*=1.+.295*(1.-coast)+.035*sin(3.14159*arc);
    offset=turn(-roll)*vec2(-612.*loose,38.*loose);
}

vec3 arcSky(vec2 p,vec3 original){
    vec3 vault=texture(streetPlate,uv).rgb;
    // Match bright paint first as the camera passes the crown of cloud.
    float h=glide(1816.,1845.,f);
    float billow=(lum(vault)-.78)*1.93+.27*(lum(original)-.63);
    float edge=(.5-uv.y)*.7+(.5-uv.x)*.24+billow;
    return mix(vault,original,smoothstep(.0,1.,h+h*(1.-h)*edge*1.62));
}

vec3 markAt(vec3 c,vec2 p,float t,vec2 pivot,float span,float roll0){
    vec2 offset;
    framing(t,pivot,span,roll0,offset);
    if(t>1831.){
        vec2 actorBase=pivot-turn(-roll0)*span*vec2(.789,-.743)+offset;
        c=catchWind(c,p,actorBase,span,roll0);
    }
    float reach=smoothstep(1812.,1834.,t);
    float swivel=.126*sin(5.1*reach)*(1.-smoothstep(1828.,1846.,t));
    vec2 mount=pivot+turn(-roll0)*vec2(0.,.743*span);
    vec3 v=vane(c,p,mount,span*.239,roll0,-.468+swivel,.743/.239-1.);
    if(t>=1836.)return v;
    // Sample a ridge from the same sky painting. Its upper lip occludes the mast.
    float front=pivot.y+157.+630.*glide(1820.,1837.,t)-398.*(1.-glide(1813.,1820.,t));
    float y=p.y-front+.182*(p.x-pivot.x);
    vec2 st=vec2(.21+.535*uv.x+.026*reach,.167+y/1340.);
    vec3 bank=texture(mural,clamp(st,.001,.999)).rgb;
    float crest=smoothstep(.38,.66,lum(bank))*smoothstep(.005,.04,st.y);
    float cover=max(crest,smoothstep(9.,125.,y));
    vec3 below=mix(bank,vec3(.837,.884,1.),.44);
    below=mix(c,below,.91*crest*(1.-smoothstep(81.,279.,y)));
    return mix(v,below,cover);
}
