#version 330
in vec2 uv;
out vec4 pixel;
uniform sampler2D sky,mitt,lyric,petal,snow,droplet,remains,token;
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
vec3 ruins(vec2 px){
    vec2 q=(px-vec2(790.,50.))/1.244+vec2(960.,0.);
    vec3 scene=texture(snow,q/vec2(1920.,819.)).rgb;
    float weight=S(9398.,9428.);
    float t=clamp(f-9424.,0.,8.);
    vec2 tip=vec2(705.,389.);
    vec2 p=q-tip;
    float h=10.+4.*weight+1.42*t*t;
    float width=1.04+.27*weight;
    vec2 pos=(p-vec2(-.38*weight,h))/vec2(width,.75+.32*weight+.2*S(9422.,9429.));
    vec4 liquid=sampleCut(droplet,pos/vec2(32.,40.)+.5);
    vec3 glass=texture(snow,(q+pos*vec2(-6.5,-3.))/vec2(1920.,819.)).rgb;
    liquid.rgb=mix(liquid.rgb,liquid.a*glass,.16);
    liquid.rgb+=.36*pow(max(0.,1.-.21*length(pos-vec2(-2.1,.5))),2.)*liquid.a;
    scene=put(scene,liquid);
    return scene;
}
vec3 garden(vec2 px){
    return texture(token,px/frame).rgb;
}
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
    if(f>=9399.&&f<9432.)c=ruins(px);
    if(f>=9432.&&f<9469.){
        vec2 q=(px-vec2(0.,36.))/1.149;
        c=texture(remains,q/art).rgb;
    }
    if(f>=9469.&&f<9503.)c=garden(px);
    if(f>=9399.&&f<9503.){
        vec2 spot=(px-vec2(1439.,227.))/vec2(487.,229.);
        c=mix(c,vec3(.968,.982,1.),(f<9432.?.58:.38)*exp(-dot(spot,spot)*1.56));
    }
    if(f>=9503.){
        float grain=smoothstep(.19,.77,c.r);
        c=mix(c,vec3(.14,.292,.629)+.125*c,.966*grain*(1.-smoothstep(.126,.39,length((uv-vec2(.769,.198))*vec2(1.27,1.)))));
    }
    float l=S(9338.,9384.);
    float w=S(9335.,9376.);
    float settle=S(9379.,9394.);
    vec2 palm=vec2(221.,868.)+vec2(-302.*(1.-w),604.*(1.-l)-15.*(1.-settle));
    vec2 q=turn(.041+.51*(1.-w))*(px-palm)/(.442-.088*(1.-l));
    vec2 g=(vec2(709.,508.)+q*vec2(-1.,1.))/vec2(1536.,1024.);
    vec4 glove=sampleCut(mitt,g);
    if(opts==1){pixel=vec4(vec3(glove.a),1.);return;}
    glove.rgb=vec3(.69,.71,.85)*glove.rgb+palmLight(g,glove.a);
    c=put(c,glove);
    if(f<9399.||f>=9503.){
        // A memory occupies no time on the physical trajectory of this petal.
        float clock=min(9398.,f)+max(0.,f-9503.);
        float b=clamp((clock-9338.)/60.,0.,1.);
        float v=clamp((clock-9338.)/57.,-.22,1.);
        vec2 from=vec2(1483.-369.*v+131.*cos(7.8*v),317.-156.*sin(5.15*v)+115.*v);
        vec2 down=arc(vec2(1614.,317.),vec2(1322.,132.),vec2(713.,242.),vec2(448.,468.),b);
        vec2 p=mix(from,down,S(9338.,9359.));
        float d=pow(clamp((clock-9398.)/13.,0.,1.),1.73);
        float rest=max(0.,clock-9412.);
        if(f>=9514.){
            d=f<9515.?.775:(f<9516.?.917:(f<9517.?.978:1.));
        }
        vec2 target=palm+vec2(9.,-19.);
        p=arc(p,vec2(354.,480.),vec2(167.,555.),target,d);
        p+=vec2(5.,-4.)*sin(.25*rest)*exp(-.1*rest);
        float a=-.36+1.78*sin(5.6*v)+3.55*v+1.57*d-.19*sin(5.3*d)+.062*sin(.25*rest);
        vec2 size=vec2(1.,.29+.71*abs(cos(4.7*v+.97+d*1.17)))*(98.+41.*max(0.,v)+28.*d);
        vec2 st=turn(-a)*(px-p)/size;
        st.y+=.37*st.x*st.x;
        vec2 shadow=st-turn(-a)*vec2(45.-39.*d,89.-81.*d)/size;
        vec4 flower=sampleCut(petal,st+.5);
        c*=1.-.55*smoothstep(.44,1.,d)*glove.a*sampleCut(petal,shadow+.5).a;
        flower.rgb*=1.+.077*st.y;
        c=put(c,flower);
    }
    if(f>=9399.&&opts==0)c=poem(c,px);
    pixel=vec4(c,1.);
}
