uniform sampler3D moisture;
// Integrate a few narrow, wind-sheared humid layers along the viewing ray.
// Using a common volume on both sides of the bridge keeps the veils in the canyon.
vec3 ravineAir(vec3 rgb,vec3 eye,vec3 d,float stop,vec2 screen){
    float amount=(.56+.44*e(2865.,2910.))*(1.-e(2970.,3012.));
    if(amount<=.0||stop<.3)return rgb;
    float depth=min(stop,68.);
    vec3 rd=d;
    float dt=depth/44.;
    float tr=1.;
    vec3 sum=vec3(0.);
    float offset=.5+.73*dust(gl_FragCoord.xy);
    float clock=(f-2865.)/30.;
    for(int k=0;k<44;k++){
        float t=(offset+float(k))*dt;
        vec3 q=eye+t*rd;
        if(q.y<1.7||q.y>55.)continue;
        float b=q.z-q.x*.274;
        float a=q.x+q.z*.22+clock*.87;
        float y=q.y+.11*q.x+.067*q.z;
        vec3 n=vec3(a*.010,b*.027,y*.033+.005*clock);
        float h=textureLod(moisture,n,0.).r;
        float h2=textureLod(moisture,n*2.62+vec3(.12,.67,-.011*clock),0.).r;
        float plane=y+4.75*(h-.5)+1.66*(h2-.5);
        float fog=.111*exp(-.24*(plane-7.4)*(plane-7.4))+
                  .132*exp(-.076*(plane-18.6)*(plane-18.6))+
                  .076*exp(-.019*(plane-37.)*(plane-37.));
        float grains=.732*h+.268*h2;
        float curl=textureLod(moisture,n*4.14+vec3(.43,.17,.027*clock),0.).r;
        float extinction=fog*smoothstep(.496,.754,grains+.12*(curl-.5))*cut(1.7,4.3,q.y)*amount;
        float alpha=1.-exp(-extinction*dt);
        vec3 white=mix(vec3(.373,.62,.962),vec3(.998,.97,1.),cut(.33,.78,grains+.143-.096*(plane-y)));
        white=mix(white,vec3(.134,.348,.755),cut(10.,52.,q.y)*.79);
        sum+=white*tr*alpha;
        tr*=1.-alpha;
    }
    return rgb*tr+sum;
}

vec3 gorgeView(vec2 p){
 float widen=e(2862.,2940.);
 float take=e(2860.,2933.);
 float recover=e(2936.,3029.);
 float rise=e(2933.,3028.);
 float turnUp=e(2926.,2992.);
 float profile=e(2987.,3028.);
 float closeUp=e(2969.,3028.);
 float feel=e(3026.,3178.);
 vec2 mark=vec2(463.+235.*feel,684.+117.*feel);
 vec2 reg=mix(vec2(608.,495.),vec2(390.,327.),take);
 reg=mix(reg,mark,e(2930.,3028.));
 float pitch=mix(.292+ .923*take,.0621,rise);
 float yaw=mix(.319-.19*widen,.0,e(2938.,3028.));
 float bank=(-.105+.215*widen)*(1.-e(2940.,3023.));
 float si=sin(yaw),co=cos(yaw),a=sin(pitch),b=cos(pitch);
 vec3 X=vec3(co,0.,-si),Y=vec3(-si*a,b,-co*a),Z=vec3(si*b,a,co*b);
 float span=mix(4.48,12.8,widen)+2.3*rise;
 float focal=mix(1322.,1036.,widen);
 float size=315.+267.*feel;
 focal=mix(focal,size*span/.661,pow(e(2954.,3028.),1.64));
 float height=.661*focal/span;
 vec3 o=-Z*span;
 vec2 scr=turn(bank)*(p-reg);
 vec3 d=Z+(X*scr.x+Y*scr.y)/focal;
 float stop=9999.;
 vec2 valley=vec2(.613+.019*feel,.483+.028*feel)+turn(-.123+.17*feel)*(p-plate*.5)/vec2(2367.+97.*feel,1431.-163.*feel);
 vec2 well=vec2(.487,.448)+turn(.02)*d.xz*vec2(.411,-.322)+o.xz*.003;
 vec2 behind=vec2(.49,.546)+d.xy*vec2(.26,.21)+o.xz*.003;
 vec2 farUV=mix(behind,valley,e(2938.,3023.));
 vec3 air=texture(organ,farUV).rgb;
 air=mix(air,print(air,vec3(.058,.21,.59),paper),.22*closeUp);
 vec3 wall=texture(depthAtlas,clamp(well,.002,.998)).rgb;
 float bottom=cut(.19,.86,d.y)*(.78+.22*take)+.23*cut(.18,.02,d.y)*(1.-rise);
 vec3 c=mix(air,wall,bottom);
 c=mix(c,vec3(.072,.244,.617),.24*(1.-closeUp));
