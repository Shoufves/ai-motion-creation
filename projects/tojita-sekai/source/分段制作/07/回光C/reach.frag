#version 330
in vec2 uv;
out vec4 pixel;
uniform sampler2D sky,mitt,lyric,petal;
uniform float f;
uniform int opts;
const vec3 paper=vec3(1.,.986,.976),ink=vec3(.041,.094,.265);
const vec2 frame=vec2(1920.,1080.), art=vec2(1672.,941.);
float S(float a,float b){return smoothstep(a,b,f);}
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec4 sampleCut(sampler2D plate,vec2 q){
    vec4 s=texture(plate,clamp(q,vec2(.0005),vec2(.9995)));
    return min(min(q.x,q.y),1.-max(q.x,q.y))<0.?vec4(0.):s;
}
vec3 put(vec3 b,vec4 p){return b*(1.-p.w)+p.rgb;}
vec2 arc(vec2 a,vec2 b,vec2 c,vec2 d,float x){
    float y=1.-x;
    return y*y*(y*a+3.*x*b)+x*x*(x*d+3.*y*c);
}
// POEM
vec3 palmLight(vec2 local,float a){
    vec3 key=vec3(.056,.113,.239);
    if(f>=9399.&&f<9432.)key=vec3(.103,.195,.362);
    if(f>=9432.&&f<9469.)key=vec3(.115,.08,.217);
    if(f>=9469.&&f<9503.)key=vec3(.229,.136,.166);
    return a*key*(.37+.27*cos(7.2*local.y+3.5*local.x));
}
void main(){
    vec2 px=uv*frame;
    float aperture=119.*S(9325.,9366.);
    if(abs(px.y-540.)>540.-aperture){pixel=vec4(0,0,0,1);return;}
    float air=S(9503.,9550.);
    vec3 c=texture(sky,(uv-.5)*(1.-.024*air)+.5+air*vec2(.007,-.011)).rgb;
    if(f>=9399.&&f<9503.){
        vec2 spot=(px-vec2(1439.,227.))/vec2(487.,229.);
        c=mix(c,vec3(.968,.982,1.),(f<9432.?.58:.38)*exp(-dot(spot,spot)*1.56));
    }
    if(f>=9503.){
        float grain=smoothstep(.19,.77,c.r);
        c=mix(c,vec3(.14,.292,.629)+.125*c,.966*grain*(1.-smoothstep(.126,.39,length((uv-vec2(.769,.198))*vec2(1.27,1.)))));
    }

    // The wrist enters with the thumb leading. Before the first cut the
    // forearm has extended and the palm is already in its final perspective.
    float l=S(9338.,9388.);
    float w=S(9335.,9382.);
    float reach=S(9352.,9396.);
    vec2 palm=vec2(348.,763.)+vec2(-341.*(1.-w)-89.*(1.-reach),541.*(1.-l)+111.*(1.-reach));
    vec2 q=turn(.067+.51*(1.-w))*(px-palm)/(.404+.036*(1.-reach)-.09*(1.-l));
    vec2 g=(vec2(709.,508.)+q*vec2(-1.,1.))/vec2(1536.,1024.);
    vec4 glove=sampleCut(mitt,g);
    if(opts==1){pixel=vec4(vec3(glove.a),1.);return;}
    glove.rgb=vec3(.69,.71,.85)*glove.rgb+palmLight(g,glove.a);
    c=put(c,glove);
    if(f<9399.||f>=9503.){
        bool held=f>=9503.;
        float b=clamp((f-9338.)/60.,0.,1.);
        float v=clamp((f-9338.)/57.,-.22,1.);
        vec2 from=vec2(1483.-369.*v+131.*cos(7.8*v),317.-156.*sin(5.15*v)+115.*v);
        vec2 down=arc(vec2(1614.,317.),vec2(1322.,132.),vec2(713.,242.),vec2(399.,455.),b);
        vec2 p=mix(from,down,S(9338.,9359.));
        float a=-.36+1.78*sin(5.6*v)+3.55*v;
        vec2 size=vec2(1.,.29+.71*abs(cos(4.7*v+.97)))*(98.+41.*max(0.,v));
        vec2 st=turn(-a)*(px-p)/size;
        st.y+=.37*st.x*st.x;
        if(held){
            // The cut has taken all the elapsed time. The narrow end is
            // pinned to the palm; a breeze rolls only the free lobes.
            float t=f-9503.;
            vec2 seat=palm+vec2(-29.,8.);
            float curl=.42*sin(.245*t)+.18*sin(.34*t+.8)+.14*sin(.108*t);
            float spin=2.165+.066*curl+.029*sin(.181*t);
            vec2 hinge=vec2(.296,.325);
            vec2 dim=vec2(166.,149.-9.*curl);
            vec2 r=px-seat;
            vec2 local=turn(-spin)*r/dim+hinge;
            float w0=smoothstep(.09,.79,length(local-hinge));
            st=turn(-spin)*(r+vec2(.4,6.3)*curl*w0)/dim+hinge;
            st.y+=.145*w0*st.x*st.x;
            vec2 sh=st-turn(-spin)*vec2(2.+w0*3.,3.+w0*(7.+3.*curl))/dim;
            float shade=.48*sampleCut(petal,sh+.5).a;
            for(int j=0;j<6;j++){
                vec2 v=vec2(cos(float(j)*1.0472),sin(float(j)*1.0472));
                shade+=.086*sampleCut(petal,sh+.5+(.009+.025*w0)*v).a;
            }
            c*=1.-.61*shade*glove.a;
            c+=vec3(.11,.013,.028)*exp(-dot(r,r)*.000114)*glove.a;
        }
        vec4 flower=sampleCut(petal,st+.5);
        if(opts==2){pixel=vec4(vec3(flower.a),1.);return;}
        flower.rgb*=1.+.077*st.y;
        c=put(c,flower);
    }
    if(f>=9399.&&opts==0)c=poem(c,px);
    pixel=vec4(c,1.);
}
