#version 330
in vec2 uv;
out vec4 pixel;
uniform sampler2D sky,mitt,offer,stems,lamp,rose,walk,weeds,petal,lyric;
uniform float f;
uniform int opts;
const vec3 pale=vec3(.68,.8,.98),paper=vec3(1.,.986,.976),pink=vec3(1.,.34,.48);
const vec3 ink=vec3(.041,.094,.265);
float cut(float a,float b,float x){return a<b?smoothstep(a,b,x):1.-smoothstep(b,a,x);}
float S(float a,float b){return smoothstep(a,b,f);}
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float box(float t,float a,float b,float p){return smoothstep(a-p,a+p,t)*smoothstep(-b-p,-b+p,-t);}
float band(float v,float w,float p){return cut(w+p,w-p,abs(v));}
float noise(vec2 q){return fract(52.982*fract(dot(floor(q),vec2(.06711056,.00583715))));}
vec4 sampleCut(sampler2D t,vec2 q){
    vec4 s=texture(t,clamp(q,vec2(.0005),vec2(.9995)));
    return min(min(q.x,q.y),1.-max(q.x,q.y))<0.?vec4(0.):s;
}
vec3 put(vec3 b,vec4 p){return b*(1.-p.w)+p.rgb;}
// VANE
vec3 station(vec2 xy){
    float t=(f-9399.)/33.;
    vec2 q=(uv-.5)*(.709-.020*t)+vec2(.574-.001*t,.454+.011*t);
    vec3 c=texture(lamp,q).rgb;
    float glow=exp(-2.76*length((q-vec2(.357,.443))*vec2(1.778,1.)));
    c+=glow*vec3(.45,.37,.29)*(.36+S(9399.,9408.)-.25*S(9410.,9429.));
    vec2 tip=vec2(.448,.493)+vec2(-.023,.045)*t;
    vec2 b=turn(.075-.073*t)*(xy-tip*vec2(1920.,1080.))/vec2(1324.+t*98.,1324.+t*98.);
    vec4 flower=sampleCut(rose,b*vec2(1.,1.77778)+vec2(.598,.284));
    c*=1.-.3*sampleCut(rose,b*vec2(.97,1.79)+vec2(.542,.328)).a*glow;
    return put(c,flower);
}
vec3 spring(vec2 xy){
    float t=(f-9432.)/37.;
    vec2 q=(uv-vec2(.62,.59))*(.935-.06*t)+vec2(.608-.019*t,.59-.008*t);
    vec3 c=texture(walk,q).rgb;
    vec2 pt=xy-vec2(763.+42.*t,474.+5.*t);
    float k=404.+64.*t;
    c=vane(c,pt,vec2(0.,k*2.),k,.0,-.55+.69*S(9434.,9451.)-.23*S(9452.,9468.),1.);
    vec2 b=(xy-vec2(-620.+128.*t-27.*sin(t*4.+uv.y*2.),466.-65.*t))/vec2(1190.,675.);
    return put(c,sampleCut(weeds,b));
}
vec2 gift(){
    float t=S(9466.,9504.);
    vec2 q=(uv-vec2(.31,.24))*(.96-.025*t)+vec2(.307,.173+.005*t);
    // Rigid registration at the helmet. The forearm turns about the elbow,
    // then the ribbon and its stem lie on the illuminated part of the glove.
    vec2 s=q*vec2(1672.,941.);
    float a=smoothstep(310.,695.,s.x)*(1.-smoothstep(1135.,1440.,s.x));
    float b=max(smoothstep(345.,538.,s.y),smoothstep(691.,956.,s.x)*smoothstep(93.,397.,s.y));
    float m=a*b;
    float maskHead=1.-smoothstep(.86,1.18,length((s-vec2(512.,105.))/vec2(235.,219.)));
    m=max(m,.42*a*smoothstep(195.,551.,s.y));
    m*=1.-maskHead;
    vec2 aim=vec2(72.+58.*t,-63.-53.*t);
    vec2 tp=s-aim-vec2(767.,575.);
    vec2 rot=turn(.137+.048*t)*tp;
    vec2 joint=mix(s,vec2(767.,575.)+rot,m);
    return joint/vec2(1672.,941.);
}
vec3 poem(vec3 b,vec2 xy){
    vec2 q=(xy-vec2(1228.,208.))/vec2(610.,122.);
    if(min(q.x,q.y)<0.||max(q.x,q.y)>1.)return b;
    vec4 ch=texture(lyric,q);
    int i=clamp(int(round((ch.x*255.-12.)/27.)),0,8);
    float hit[9]=float[9](9399.,9407.,9432.,9437.,9443.,9469.,9478.,9503.,9515.);
    float t=f-hit[i];
    float edge=1.-smoothstep(t*.7+.42,t*.7+.82,q.y+q.x*.11);
    vec3 color=f<9432.?paper:ink;
    if(f>=9503.)color=paper;
    return mix(b,mix(color,vec3(1.,.47,.61),.64*(1.-smoothstep(-.1,3.7,t))),ch.a*edge);
}
void main(){
    vec2 px=uv*vec2(1920.,1080.);
    float aperture=119.*S(9325.,9366.);
    if(abs(px.y-540.)>540.-aperture){pixel=vec4(0,0,0,1);return;}
    vec2 qt=gift();
    float driftBack=S(9503.,9550.);
    vec2 skyuv=(uv-.5)*(1.-.024*driftBack)+.5+driftBack*vec2(.007,-.011);
    vec3 c=texture(sky,skyuv).rgb;
    if(f>=9503.){
        float grain=smoothstep(.19,.77,c.r);
        c=mix(c,vec3(.14,.292,.629)+.125*c,.966*grain*(1.-smoothstep(.126,.39,length((uv-vec2(.769,.198))*vec2(1.27,1.)))));
    }
    if(f>=9399.&&f<9432.)c=station(px);
    if(f>=9432.&&f<9469.)c=spring(px);
    if(f>=9469.&&f<9503.)c=texture(offer,qt).rgb;
    // Fixed wrist in all four shots. She raises the heel of the hand last.
    float l=S(9341.,9389.);
    float w=S(9337.,9381.);
    float settle=S(9381.,9396.);
    vec2 palm=vec2(1241.,736.)+vec2(296.*(1.-w),686.*(1.-l)-14.*(1.-settle));
    float theta=.055+.49*(1.-w);
    vec2 q=turn(-theta)*(px-palm)/(.640-.142*(1.-l));
    vec2 g=(vec2(709.,508.)+q)/vec2(1536.,1024.);
    vec4 glove=sampleCut(mitt,g);
    vec3 key=vec3(.065,.094,.203);
    if(f>=9399.&&f<9432.)key=vec3(.098,.146,.32);
    if(f>=9432.&&f<9469.)key=vec3(.139,.115,.283);
    if(f>=9469.&&f<9503.)key=vec3(.248,.152,.178);
    float wt=.53+.27*cos(7.2*g.y+3.5*g.x);
    glove.rgb=vec3(.69,.71,.85)*glove.rgb+glove.a*key*(wt-.16);
    c=put(c,glove);
    if(f>=9469.&&f<9503.){
        float extent=texture(stems,qt).r;
        c=mix(c,texture(offer,qt).rgb,extent);
    }
    if(f<9399.||f>=9503.){
        float time=min(f,9398.)-9338.;
        float v=clamp(time/57.,-.22,1.);
        float linger=max(0.,f-9503.);
        vec2 end=palm+vec2(-24.,-20.)+vec2(8.,-7.)*sin(linger*.112);
        vec2 drift=vec2(1483.-369.*v+131.*cos(7.8*v),317.-156.*sin(5.15*v)+115.*v);
        vec2 p=mix(drift,end,smoothstep(.49,1.,v));
        float a=-.36+1.78*sin(5.6*v)+3.55*v-.09*sin(linger*.158);
        vec2 axes=vec2(1.,.29+.71*abs(cos(4.7*v+.97)))*(98.+93.*max(0.,v));
        vec2 st=turn(-a)*(px-p)/axes;
        st.y+=.37*st.x*st.x;
        float table=smoothstep(.79,.99,v);
        vec2 shadowUV=st-turn(-a)*vec2(15.-8.*table,53.-42.*table)/axes;
        vec4 bud=sampleCut(petal,st+.5);
        c*=1.-.61*table*glove.a*sampleCut(petal,shadowUV+.5).w;
        bud.rgb*=1.+.087*st.y;
        c=put(c,bud);
    }
    if(f>=9399.&&opts==0)c=poem(c,px);
    pixel=vec4(c,1.);
}
