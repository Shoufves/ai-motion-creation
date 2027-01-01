#version 330
//sky05
uniform vec4 view,pulse;
uniform int cel;
uniform sampler2D portrait;
in vec2 uv,plane;
in float sweep;
out vec4 color;
void main(){
    vec4 rgba=texture(portrait,uv);
    if(rgba.a<.007)discard;
    vec3 orig=rgba.rgb/max(rgba.a,.001);
    vec2 p=uv*vec2(1152,1728);
    float t=pulse.y,dark=pulse.z;
    vec4 a=texture(paint,vec2(.82,1.)*uv+.07);
    vec4 b=texture(filament,uv*2.6);
    float fiber=(a.a-.5)*.11+(b.g-.5)*.07;
    float l=dot(orig,vec3(.25,.48,.27));
    float slant=plane.y+.225*plane.x;
    float oblique=ss(.62,.59,slant-.12*sin(.65*t)+.045*a.r+.01*sweep);
    float shade=ss(.07,.94,dark);
    float softshadow=ss(.49,.75,slant+.072*sin(t*.52)-.05*b.b);
    vec3 v=orig;
    vec3 low=vec3(.026,.049,.186);
    vec3 mid=vec3(.165,.254,.601);
    vec3 lilac=vec3(.68,.728,.96);
    vec3 white=vec3(.997,.992,.984);
    if(cel>=5){
        // White hair picks up both the blue edge of the upper sky and the light of the break.
        float glint=ss(.735,.95,l);
        vec3 shadow=mix(mid,lilac,ss(.45,.905,l+fiber));
        v=mix(shadow,white,glint);
        if(cel==5)v=mix(v,vec3(.39,.55,.89),.31);
        if(cel==6||cel==8)v=mix(v,white,.53);
        if(p.x>600. && p.y<148. && orig.r+.085<orig.b)v=vec3(.085,.34,.86)+vec3(.15)*l;
        float edge=ss(.5,.8,l)*(1.-glint);
        float dawn=ss(.0,.86,plane.y+.1*a.b-.03*sweep);
        v+=edge*(.24-.19*shade)*vec3(.6,.3,.24);
        v=mix(v,vec3(.59,.715,.95),.26*dark*softshadow);
        v+=.12*vec3(.61,.28,.15)*glint*ss(.35,.14,plane.y);
        if(pulse.w>.5){
            vec4 sky=texture(cloud,plane*vec2(.75,.75)+vec2(.11,.19-.013*t));
            v=mix(v,(vec3(.18,.37,.83)+sky.g*.73),.46*sky.a*ss(.78,.16,uv.x)*ss(.49,.85,l));
        }
    }else if(cel==0||cel==3){
        v=mix(vec3(.09,.093,.279),vec3(.945,.559,.721),ss(.22,.64,l+.045*sweep+fiber*.6));
        v=mix(v,mid,.18*softshadow+.13*shade);
    }else{
        v=mix(low,mid,ss(.098,.373,l+.5*fiber));
        if(l>.46){
            v=mix(vec3(.365,.48,.829),vec3(1.,.921,.891),ss(.539,.883,l+.32*fiber));
            if(cel==1)v=mix(v,lilac,.41);
        }
        v*=1.-.13*softshadow;
        v+=oblique*vec3(.043,.062,.14);
    }
    float glaze=ss(.017,.0,abs(slant-.64+.19*sin(.53*t)+.024*b.r));
    v+=vec3(.078,.088,.144)*glaze*shade;
    vec2 stepUV=vec2(2.5/1152.,-3./1728.);
    float rim=ss(.38,.03,texture(portrait,uv+stepUV).a);
    if(cel<5)v=mix(v,vec3(.906,.942,1.),.64*rim*(.46+.54*oblique));
    v+=fiber*.18;
    v=mix(v,vec3(.62,.768,1.),.116*softshadow+.12*ss(1.01,.29,view.z));
    color=vec4(v*rgba.a,rgba.a);
}
