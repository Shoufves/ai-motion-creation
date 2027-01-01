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

uniform vec4 view,wingPos;
uniform vec2 spinDepth;
uniform sampler2D eyelash,botany;
uniform sampler2D objects,folio,cloud,profile,city,spires,lattice,tide,figure,snow,billow;
// SOURCE
// TITLES
vec3 back(vec2 px){
    float air=S(9503.,9550.);
    vec3 c=texture(sky,(uv-.5)*(1.-.024*air)+.5+air*vec2(.007,-.011)).rgb;
    if(f>=9399.&&f<9503.){
        vec2 spot=(px-vec2(1439.,227.))/vec2(487.,229.);
        c=mix(c,vec3(.968,.982,1.),(f<9432.?.58:.38)*exp(-dot(spot,spot)*1.56));
    }
    if(f>=9503.){
        float grain=smoothstep(.19,.77,c.r);
        c=mix(c,vec3(.14,.292,.629)+.125*c,.966*(1.-S(9542.,9553.))*grain*(1.-smoothstep(.126,.39,length((uv-vec2(.769,.198))*vec2(1.27,1.)))));
    }


    return c;
}
vec3 handlook(vec3 c,vec2 px,float z){
    float lag=S(9545.,9554.);
    float a=clamp((f-9546.)/8.,0.,1.);
    float pull=a*a*(1.16-.16*a);
    vec2 palm=vec2(348.,763.)+vec2(-6.,28.)*lag+vec2(-678.,540.)*pull;
    float scale=1.+.81*pull;
    vec2 p=(turn(.025*lag-.28*pull)*(px-palm))/scale;
    vec2 g=(vec2(709.,508.)+turn(.067)*p/.404*vec2(-1.,1.))/vec2(1536.,1024.);
    vec4 glove=sampleCut(mitt,g);
    glove.rgb=suede(g,glove);
    if(f<9556.)c=put(c,glove);
    vec2 st;
    float t=f-9503.;
    float floatup=S(9544.,9550.);
    vec2 seat=wingPos.xy;
    float curl=.42*sin(.245*t)+.18*sin(.34*t+.8)+.14*sin(.108*t);
    float spin=spinDepth.x-.066+.066*curl+.029*sin(.181*t);
    vec2 hinge=mix(vec2(.296,.325),vec2(0.),S(9546.,9552.));
    vec2 dim=wingPos.zw-vec2(0.,9.*curl);
    vec2 r=px-seat;
    vec2 local=turn(-spin)*r/dim+hinge;
    float w0=smoothstep(.09,.79,length(local-hinge));
    st=turn(-spin)*(r+vec2(.4,6.3)*curl*w0)/dim+hinge;
    st.y+=(.145+.17*floatup)*w0*st.x*st.x;
    vec2 sh=st-turn(-spin)*vec2(2.+w0*3.,3.+w0*(7.+3.*curl))/dim;
    float shade=.48*sampleCut(petal,sh+.5).a;
    for(int j=0;j<6;j++){
        vec2 v=vec2(cos(float(j)*1.0472),sin(float(j)*1.0472));
        shade+=.086*sampleCut(petal,sh+.5+(.009+.025*w0)*v).a;
    }
    c*=1.-.61*(1.-floatup)*shade*glove.a;
    c+=vec3(.11,.013,.028)*exp(-dot(r,r)*.000114)*glove.a*(1.-floatup);
    vec4 flower=sampleCut(petal,st+.5);
    flower.rgb*=1.+.077*st.y;
    float backlit=smoothstep(.1,.84,sin(.13*t+st.x));
    flower.rgb+=floatup*flower.a*(.24*vec3(1.,.85,.78)*backlit*smoothstep(-.48,.16,st.y)-.19*(1.-backlit)*vec3(.38,.84,.61));
    if(f<9555.||z>spinDepth.y||z<.04)c=put(c,flower);
    return c;
}
// GLASS
vec3 cusp(vec2 p);
void main(){
    vec2 px=uv*frame;
    if(opts==17){pixel=vec4(reflection(px),1.);return;}
    if(f>=10016.){pixel=vec4(cusp(px),1.);return;}
    if(f>=9899.){pixel=vec4(ascent(px),1.);return;}
    if(f>=9808.){pixel=vec4(release(px),1.);return;}
    if(abs(px.y-540.)>421.){pixel=vec4(0.,0.,0.,1.);return;}
    if(f>=9688.){pixel=vec4(reflection(px),1.);return;}
    vec3 base=back(px);
    vec2 k=(px-vec2(960.,540.))/1080.;
    vec2 q=turn(-view.z)*(k-vec2(.07,-.03));
    float over=S(9607.,9661.);
    float into=S(9546.,9556.);
    vec2 b=turn(.1-.77*over)*(q+vec2(-.62*view.x,.23*view.y));
    vec3 c=texture(cloud,.5+.5*tanh(b*vec2(1.08,1.91))).rgb;
    c=mix(c,texture(tide,.5+.5*tanh(vec2(.92,1.61)*(b-.26))).rgb,.09+.58*over);
    c=mix(c,paper,.061+.148*over);
    vec4 obj=texture(objects,uv);
    float fog=1.-sm(21.,148.,obj.a);
    if(over>0.)fog=max(fog,.88*over+.12*over*sm(.32,.77,c.b-c.r));
    if(obj.a>.041)c=mix(c,obj.rgb,.99*fog);
    float start=sat((f-9545.)/11.);
    vec3 inrush=texture(sky,(uv-vec2(.436,.481))/(1.+start*start*4.)+vec2(.436,.481)).rgb;
    vec3 cloudfront=mix(base,inrush,S(9545.,9548.));
    float dist=length(k-vec2(-.09,0.));
    float advance=1.-sm(-.16,.095,dist+.30*inrush.r-1.4*into);
    c=mix(cloudfront,c,advance);
    vec2 lift=(px-vec2(1500.,242.))/vec2(431.,111.);
    float dark=S(9545.,9549.)*(1.-S(9660.,9689.));
    c=mix(c,ink,.78*dark*exp(-pow(dot(lift,lift)*.8,2.)*.38));
    c=handlook(c,px,obj.a);
    if(f>=9679.)c=counter(c,px);
    c=first(c,px);
    pixel=vec4(c,1.);
}
