layout(location=0) out vec4 color;
layout(location=1) out vec4 advect;
vec3 seapaint(vec2 q){
    // Oblique crossing swell. The sharp, broken strokes stay in world space.
    vec2 b=vec2(sin(q.x*.094+q.y*.179),cos(q.y*.077-q.x*.182));
    vec2 r=(q+1.336*b)*vec2(.0179,.0227);
    vec2 a=abs(fract(.5*r+vec2(.15,.094))-.5)*2.;
    vec3 big=texture(bay,vec2(.149+.814*a.x,.625+.363*a.y)).rgb;
    vec2 t=abs(fract((q.yx+vec2(q.x*.187,0.)+b)*vec2(.0351,.0628))-.5)*2.;
    vec3 fleck=texture(bay,vec2(.085+.857*t.x,.664+.328*t.y)).rgb;
    return mix(big,fleck,.43);
}
void main(){
    vec2 p=gl_FragCoord.xy/wh;
    vec3 D=normalize(pixelRay(p*vec2(1600,900)));
    vec3 c=sky(D);
    vec3 shutter=eye+D*10000.;
    if(D.y<.0){
        float l=-eye.y/min(-.0001,D.y);
        vec3 P=eye+l*D;
        shutter=P-vec3(0.,0.,velocity);
        vec2 q=P.xz+vec2(.0039*(f-3994.),miles);
        vec3 surf=seapaint(q);
        float u=lum(surf);
        float h=ss(0.,1.,-D.y);
        float direct=shade(P);
        float dist=ss(5.,153.,l);
        vec3 tide=mix(vec3(.021,.145,.492),vec3(.226,.718,1.05),ss(.161,.578,u));
        vec3 sea=mix(tide,surf,.699);
        vec3 reflected=sky(D*vec3(1.,-1.,1.));
        sea=mix(sea,reflected,.53*pow(1.+D.y,6.));
        sea=mix(sea,vec3(.59,.854,1.036),ss(57.,440.,l));
        vec2 d=vec2(surf.x-surf.z+.496,u-.347)*mix(.026,.005,dist);
        vec4 rc=texture(reflection,clamp(p+d,.001,.999));
        vec3 blue=vec3(.081,.231,.531);
        sea=mix(sea,rc.rgb*vec3(.715,.891,1.086)+blue*.134,(.559+.211*dist)*rc.a);
        sea*=mix(vec3(.259,.303,.636),vec3(1.),direct);
        sea+=ss(.624,.884,u)*vec3(1.,.847,.749)*(.168+.653*direct);
        float glint=ss(.035,.0,abs(surf.r-.46))*ss(.517,.76,lum(surf))*ss(18.,6.,l);
        sea+=glint*vec3(.99,.653,.513);
        // Air pressure first, then a low fan on unbroken water, never a rift.
        float back=-P.z;
        float tt=f-3994.-back/max(1.24,1.24+.0062*(f-3994.)+.006*max(0.,f-4119.));
        float crosswind=1.97*sin(tt*.035)-.75*sin(tt*.062+.04);
        float dx=P.x-crosswind;
        float track=abs(dx)-.239*max(back,0.);
        float shear=abs(track+.963*(u-.32)+.137*sin(q.y*1.91+q.x));
        float tear=ss(.297+.015*back,.0,shear)*ss(.308,.543,u);
        float tail=window(-.156,2.076,8.,35.,back);
        float foam=tear+.54*ss(.312,.0,abs(dx-.16*(u-.3)))*ss(.177,.63,u);
        vec3 glimmer=mix(sea,vec3(.859,.974,1.),ss(.24,.668,u));
        sea=mix(sea,glimmer,.773*tail*min(foam,1.));
        sea+=vec3(.019,.056,.075)*ss(1.92,.0,shear)*tail;
        // Louver light is anchored to the slits in the two suspended roof panels.
        // The water samples it at the foot of a raked ray; no screen-space pulse.
        vec2 g=P.xz+vec2(0.,miles);
        float aperture=window(319.,353.,535.,616.,g.y)*ss(124.,37.,l);
        float hZ=g.y+3.5+g.x*.504+.34*surf.r;
        float end=window(521.,577.,669.,690.,g.y);
        float slot=0.;
        const float gaps[11]=float[](346.,361.5,375.,402.,419.5,441.,456.,485.,534.,563.,599.);
        for(int z=0;z<11;z++){
            float r=abs(hZ-gaps[z]);
            float halfspan=1.184+1.03*sin(1.7+3.58*float(z));
            slot=max(slot,ss(halfspan+.21,halfspan-.096,r)*.698+.302*ss(halfspan+1.073,halfspan,r));
        }
        float x=abs(g.x+.08*(hZ-412.)-.55*surf.g);
        float slit=ss(1.241,.76,x)*ss(92.,10.,abs(g.y-387.));
        float incomingSun=(.65+.31*u)*ss(18.,6.,abs(g.x));
        float spark=clamp(max(slit,slot)*aperture*incomingSun,0.,1.);
        vec3 stained=mix(vec3(.114,.394,.941),vec3(.927,.896,1.),ss(.218,.61,u));
        sea=mix(sea,stained,spark);
        sea+=vec3(.38,.233,.202)*ss(.58,.89,u)*spark;
        float slit2=ss(1.11,.611,abs(abs(g.x+.019*(g.y-610.))-2.75-.327*surf.b));
        sea=mix(sea,glimmer,.7*end*slit2);
        float bank=ss(.213,.0,abs(P.y))*ss(6.97,9.91,abs(g.x))*ss(17.,11.,abs(g.x));
        sea+=vec3(.158,.218,.253)*bank*ss(.539,.793,u);
        c=mix(c,sea,ss(.001,.018,-D.y));
    }
    advect=vec4(speed(shutter,p),0.,1.);
    color=vec4(c,1.);
}
