#version 330
//sky05
in vec3 vtx;
in vec4 uv;
flat in vec2 tint;
uniform vec4 ride,wave;
uniform int page,layer;
uniform float side;
out vec4 color;
void main(){
    vec2 tc=vec2(uv.x*.037+.21*side,uv.y);
    vec4 g=texture(paint,tc*.72);
    vec4 h=texture(filament,tc*.4);
    vec4 brush=texture(foil,tc*vec2(.74,1.7)+g.ba*.035);
    vec4 dry=texture(foil,tc*vec2(3.41,5.73));
    float facet=.5*g.b+.23*brush.r+.29*dry.g+.21*h.a;
    float light=dot(normalize(cross(dFdx(vtx),dFdy(vtx))),vec3(.44,.82,.35));
    float rim=abs(uv.y-.5);
    float grain=facet-.22+.21*light;
    vec3 c=glacier(grain);
    float angle=uv.x*.037+.22*side;
    float u=fract(uv.x*.021+side*.26);
    float d=abs(uv.y-.52+.16*sin(angle*5.)+.131*(h.r-.5)+.086*(brush.g-.5))+.08*(g.g-.3);
    if(page==0){
        c=side>0.?beryl(grain):glacier(grain);
        c=mix(c,orchid(.24+facet*.75),ss(.194,.026,d));
        c=mix(c,mix(ice,leaf,brush.g),ss(.104,.048,d));
    }else{
        c=side>0.?glacier(grain-.1):orchid(grain);
        c=mix(c,beryl(grain+.06),ss(.24,.13,d));
        c=mix(c,ice,ss(.132,.06,d)*ss(.35,.64,facet));
    }
    float v=uv.z;
    if(layer==0){
        if(rim>.343+.12*h.b+.047*dry.g)discard;
        c=mix(c,ink,ss(.32,.53,rim)*.79);
        c=mix(c,ice,ss(.835,1.,facet+.2*light)*.81);
        c+=.085*(dry.a-.5);
    }else if(layer==1){
        float sidecut=abs(v-.5);
        if(sidecut>.413+.088*g.g+.093*dry.b)discard;
        float ridge=ss(.42,.46,sidecut);
        vec3 blade=tint.x<.28?orchid(grain):tint.x<.66?beryl(grain+.11):glacier(grain+.06);
        c=mix(blade,ice,ridge+.89*ss(.18,.02,abs(v-.33-.133*h.g)));
        if(v>.68)c=mix(c,ink,.56);
    }else c=tint.x<.12?rose:tint.x<.46?leaf:ice;
    c=mix(c,vec3(.218,.502,.991),ss(26.,83.,1./gl_FragCoord.w)*.72);
    color=vec4(c,1.);
}
