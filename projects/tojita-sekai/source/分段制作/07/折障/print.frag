uniform sampler2D early,vessel,wave,high,palm,ribs,inprint;
uniform vec4 cue;
uniform float phase;
vec3 motif(float k,vec2 uv){
    uv=clamp(uv,.002,.998);
    if(k<-.5 || k>4.5)return mix(royal,ivory,texture(inprint,vec2(uv.x,1.-uv.y)).r);
    if(k<.5)return texture(early,uv).rgb;
    if(k<1.5)return texture(vessel,uv).rgb;
    if(k<2.5)return texture(wave,uv).rgb;
    if(k<3.5)return texture(high,uv).rgb;
    return texture(palm,uv).rgb;
}
void main(){
    vec2 p=turn(-phase)*pos();
    float side=.804;
    float z=.94+.31*sin(3.4*cue.y)+.06*sin(cue.y*13.)-.64*cue.z;
    vec2 w=p*z;
    w+=vec2(.066*w.y*w.y,-.038*w.x*w.x);
    float steps=2.19;
    w.x+=cue.x*steps;
    float sector=floor(w.x/steps+.5);
    float x=w.x-sector*steps;
    float radius=.149;
    vec2 c=abs(vec2(x,w.y))-vec2(.98,side)+radius;
    float d=length(max(c,0.))+min(max(c.x,c.y),0.)-radius;
    float hmax=abs(w.y)-side;
    vec2 ad=.5+vec2(.456*x-.013+.087*sin(sector+3.8*cue.y),
                     w.y*.55-.062+.05*cos(cue.y*6.))+.022*p;
    vec3 photo=motif(sector,ad);
    vec4 filt=texture(ribs,st);
    float sideink=texture(inprint,vec2(fract(.32*w.x),1.-fract(w.y))).r;
    float gate=abs(sector-cue.x);
    vec3 print0=mix(ink,ivory,smoothstep(.36,.48,dot(photo,vec3(.24,.65,.11))));
    print0=mix(mint,print0,.83);
    photo=mix(photo,print0,.66*smoothstep(.34,1.02,gate));
    vec3 col=photo;
    if(d>0.)col=ivory;
    if(d>.02)col=mix(pink,ivory,.63+.31*filt.b);
    if(abs(d-.049)<.012)col=royal;
    if(abs(d-.059)<.004)col=ink;
    if(abs(d+.019)<.008)col=ivory;
    if(hmax>.123)col=mix(royal,ink,sideink);
    if(abs(hmax-.194)<.026)col=sector>=2.?rose:mint;
    if(hmax>.29)col=mix(ivory,blue,filt.r);
    if(abs(hmax-.268)<.006)col=ivory;
    if(abs(x)<.89&&hmax>.24&&hmax<.367)col=mix(ink,royal,sideink);
    color=vec4(col,1.);
}
