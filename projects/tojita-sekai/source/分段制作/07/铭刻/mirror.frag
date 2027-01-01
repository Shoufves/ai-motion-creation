#version 330 core
// Screen-space origin is the fixed centre of the rotating lake.
uniform sampler2D leftPage;
uniform sampler2D rightPage;
uniform sampler2D roman;
uniform float F;
uniform vec2 full;
out vec4 result;

const float PI=3.14159265359;
const vec3 snow=vec3(.992,1.,1.), glacier=vec3(.49,.77,1.);
const vec3 pink=vec3(1.,.49,.714),foam=vec3(.38,.995,.943);
const float on[6]=float[6](8073.,8083.,8090.,8094.,8105.,8117.);
const float centre[6]=float[6](112.,310.,439.,607.,829.,1020.);
const vec2 jewels[6]=vec2[6](vec2(122,161),vec2(341,115),vec2(412,120),
    vec2(600.5,121.5),vec2(834,94),vec2(1066,97));

float h(float a,float b,float x){return smoothstep(a,b,x);}
float beat(float age,float peak,float end){return h(-.6,peak,age)*(1.-h(peak,end,age));}
float sq(float v){return v*v;}
vec4 over(vec4 a,vec4 b){return a+b*(1.-a.a);}
vec4 ink(vec3 c,float a){return vec4(c*a,a);}
vec3 pigment(float i){
    return i<.5?snow:i<1.5?glacier:i<2.5?pink:i<3.5?foam:vec3(.8,.945,1.);
}
vec4 glint(vec2 p,vec2 size,float value){
    vec2 d=abs(p/size);
    float tip=pow(sqrt(d.x)+sqrt(d.y),2.);
    float a=(1.-h(.81,1.05,tip))+.43*exp(-3.3*length(d));
    return ink(mix(snow,foam,h(.0,1.,tip)*.55),clamp(a*value,0.,1.));
}
vec4 glyph(int i,vec2 q,float lod){
    vec2 uv=q-vec2(centre[i],150.);
    if(abs(uv.x)>206.5||abs(uv.y)>191.)return vec4(0.);
    uv=(uv+vec2(208.,192.)+vec2((i%3)*416,0))/vec2(1248,384);
    if(i<3)return textureLod(leftPage,uv,lod);
    return textureLod(rightPage,uv,lod);
}
vec4 english(vec2 q,float lod){
    return textureLod(roman,(q+vec2(90,42))/vec2(1280,384),lod);
}
vec4 paper(vec4 tex,vec2 q,float shine){
    float a=tex.a;
    if(a<=.002)return vec4(0.);
    float i=tex.b*5.1/a;
    vec3 c=pigment(i);
    // Slim secondary facet where the light comes through the same sheet.
    float plane=h(.0,.9,sin(q.x*.015+q.y*.006))*h(130.,310.,q.y);
    if(i<.5)c-=vec3(.103,.055,.007)*plane;
    return ink(mix(c,snow,clamp(shine,0.,.96)),a);
}

vec4 kana(vec2 p,float lod){
    vec4 color=vec4(0.);
    float x=438.-110.*h(8080.,8085.,F)-72.*h(8088.,8092.,F)
        -166.*h(8092.,8098.,F)-90.*h(8103.,8109.,F);
    float s=1.+.145*(1.-h(8079.,8096.,F));
    vec2 q=p/s+vec2(550.-x,150.+8.*(1.-h(8082.,8095.,F)));
    for(int i=0;i<6;i++){
        float age=F-on[i];
        if(age<0.)continue;
        vec2 v=q-jewels[i];
        float early=1.-h(-.45,3.25,age);
        vec2 j=q;
        if(i==0){
            // Doors close from opposite sides. The slit in the centre stays still.
            j.x-=early*sign(v.x)*min(34.,.38*abs(v.x));
            j.y+=early*clamp(v.x*.4,-27.,27.);
        }else if(i==1){j-=early*vec2(7.+v.y*.27,-23.);}
        else if(i==2){j+=early*vec2(9.,17.);}
        else if(i==3){j.y+=early*31.*sign(v.x+12.);}
        else if(i==4){j.y+=early*clamp(-.45*v.y,-17.,23.);}
        else {j.x-=early*24.;j.y+=early*17.;}
        vec4 a=glyph(i,j,lod);
        float delay=8.*a.g/max(a.a,.01);
        float pen=age+.45-delay*.67;
        float distanceToCut;
        if(i==0)distanceToCut=abs(v.y+.15*v.x)/111.;
        else if(i==3)distanceToCut=abs(v.y)/144.;
        else if(i==4)distanceToCut=abs(v.y+14.)/177.;
        else distanceToCut=clamp((v.y+v.x*.35+58.)/143.,0.,1.);
        float open=h(-.2,.18,pen*.61+.19-distanceToCut);
        float spec=beat(age,1.,6.2);
        float ring=exp(-sq((length(v*vec2(.81,1.3))-age*24.)/13.));
        vec4 facet=paper(a,j,.68*ring+.15*spec)*open;
        if(early>.0 || spec>.0){
            // Thin, opposing split plates travel through real counters.
            vec2 shift=vec2(1.,-.4)*(4.25*spec+3.5*early)*sign(v.y+.24*v.x);
            float k=glyph(i,j+shift,lod).a;
            float r=glyph(i,j-shift,lod).a;
            vec4 prism=over(ink(foam,k*.91),ink(pink,r*.89));
            facet=over(facet,prism*open*clamp(.9*spec+.79*early,0.,1.));
        }
        if(age<7.){
            float strength=beat(age,.35,5.);
            vec2 size=(i==3||i==0)?vec2(93.,42.):vec2(26.,18.);
            facet=over(glint(v,size,strength),facet);
        }
        color=over(facet,color);
    }
    if(F<8108.){
        // The cut point is carried by 才, then by the middle column of 世.
        float t=F-8073.;
        vec2 v=q-jewels[0];
        float len=60.+215.*h(-.5,4.,t)+190.*h(7.,17.,t);
        float w=max(.0,1.-abs(v.x)/len);
        float slit=1.-h(.23,1.14,abs(v.y+.00012*v.x*v.x)*(.68+.82*h(0.,10.,t)));
        vec4 line=ink(v.x<0.?foam:snow,w*slit*(1.-h(5.,17.,t)));
        color=over(color,line);
        if(F>8090.) {
            v=q-jewels[3];float g=F-8092.;
            float curve=v.y+.000067*v.x*v.x;
            float seam=(1.-h(.25,1.35,abs(curve)))*(1.-h(70.,380.,abs(v.x)))*beat(g,2.5,13.);
            color=over(color,ink(foam,seam));
        }
    }
    return color;
}

vec4 ripple(vec2 p,float lod){
    vec2 q=p+vec2(539.,150.);
    float t=F-8168.;
    if(t<0.)return paper(english(q,lod),q,0.);
    // Travelling caustics break up only the ink, never the underlying picture.
    vec2 d=p-vec2(26.,5.);
    float rho=length(d*vec2(1.,2.63));
    float r=rho+4.*sin(p.y*.078+p.x*.021)+6.*sin(.099*p.y-.014*p.x);
    float reach=clamp(t/19.,0.,1.);
    float radius=mix(-28.,860.,pow(reach,1.14));
    float wave=radius-r;
    float wet=h(-57.,84.,wave);
    float side=sign(d.x);
    float slope=d.y*.102+sin(p.x*.019-t*.29)+sin(.019*rho-.24*t);
    float bank=sin(slope+.5*sin(slope*1.82)+.3*cos(.082*wave));
    float crest=sin(.079*wave+.5*bank);
    float bend=wet*(1.-h(125.,267.,wave));
    vec2 slopeDir=d/max(rho,1.);
    vec2 delta=bend*(slopeDir*(27.*crest-22.)+vec2(side*bank*20.,bank*6.));
    float blade=h(-.25,.95,cos(slope-.32));
    float surface=wave+22.*bank-25.*crest;
    float cover=1.-h(25.,132.,surface);
    vec4 hit=paper(english(q-delta,lod+.9*bend),q,.45*bend)*cover;
    if(wave> -60.&&wave<282.){
        // The backs of the broken letters are reflected in successive troughs.
        float w=beat(wave+53.,139.,332.);
        vec2 dq=slopeDir*(23.+34.*crest)+vec2(side*17.*bank,bank*14.);
        vec4 back=english(q-dq+vec2(0.,8.*crest),lod+.7);
        vec3 color=mix(glacier,foam,h(-.92,.74,crest));
        hit=over(hit,ink(mix(color,snow,.4),back.a*w*blade));
        float curl=sin(.17*wave+bank);
        vec4 tip=english(q-dq*1.9+vec2(0.,9.*curl),lod+.8);
        hit=over(hit,ink(mix(pink,snow,.26),.84*tip.a*w*h(.78,.99,curl)));
        // A crescent catches the lip, but only where the pen has touched the lake.
        float arc=(1.-h(.8,4.4,abs(wave-54.)))*back.a;
        hit=over(ink(foam,arc*.85),hit);
    }
    hit=over(glint(d,vec2(86.,19.),beat(t,.95,4.5)),hit);
    return hit*(1.-h(16.1,19.,t));
}

vec4 title(vec2 p){
    if(F<8073.||F>=8187.)return vec4(0.);
    if(F<=8136.)return kana(p,1.);
    if(F>=8149.)return ripple(p,1.);
    // Positive X rotation in a top-down coordinate system, top edge comes forward.
    float hinge=F-8142.+.51*(1.-sq(p.x/590.));
    float u=h(-5.4,5.6,hinge);
    float angle=PI*(u-.021*beat(F-8136.,1.6,4.)+.018*beat(F-8145.,1.5,4.));
    float c=cos(angle),s=sin(angle);
    float div=c-p.y*s/1470.;
    vec4 face=vec4(0.);
    float edge=pow(abs(s),3.);
    if(abs(div)>.011){
        float v=p.y/div;
        vec2 q=vec2(p.x*(1.+v*s/1470.),v);
        float lod=1.+clamp(-.66*log2(abs(c)+.01),0.,2.4);
        if(abs(v)<188.){
            if(c>=0.)face=kana(q,lod);
            else {q.y=-q.y;face=ripple(q,lod);}
            face.rgb=mix(face.rgb,face.a*mix(glacier,foam,.5+.5*sign(p.y)),edge*.5);
        }
    }
    vec2 e=p;
    e.y+=edge*(1.65*sin(.009*e.x+F-8142.)-.8);
    float rim=(1.-h(0.,1.95,abs(e.y)))*(1.-h(396.,612.,abs(e.x)));
    vec3 col=mix(pink,foam,h(-402.,374.,p.x));
    face=over(face,ink(col,rim*edge));
    face=over(glint(e,vec2(291.,22.),edge*.97),face);
    return face;
}

void main(){
    vec2 p=(gl_FragCoord.xy/full-.5)*vec2(1440.,540.);
    result=title(p);
}
