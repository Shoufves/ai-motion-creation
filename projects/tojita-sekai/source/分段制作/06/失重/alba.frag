#version 330
//sky05
uniform sampler2D portrait;
uniform int cel;
in vec2 uv;
out vec4 color;
void main(){
    vec4 rgba=texture(portrait,uv);
    if(rgba.a<.005)discard;
    vec3 p=rgba.rgb/max(rgba.a,.004);
    vec4 a=texture(paint,uv*2.1);
    vec4 g=texture(filament,uv*1.85+.03);
    float impasto=.63*a.r+.37*a.a+.35*g.g-.61;
    float value=dot(p,vec3(.25,.52,.23));
    vec3 light=vec3(.99,.99,1.);
    float flare=ss(.14,.24,uv.y)*ss(.58,.305,uv.y+.08*impasto);
    vec2 off=vec2(.00064,-.00236);
    float edge=1.-texture(portrait,uv+off).a;
    if(cel==0){
        float skin=ss(.39,.72,value);
        vec3 dress=mix(vec3(.029,.055,.163),vec3(.309,.415,.669),ss(.1,.45,value+.14*impasto));
        vec3 shoulder=mix(vec3(.304,.379,.68),vec3(1.,.89,.903),ss(.43,1.,value+.071*impasto));
        vec3 silk=mix(dress,shoulder,skin);
        float softcast=ss(.754,.56,uv.y+.11*impasto-.47*(uv.x-.48));
        p=mix(silk,vec3(.277,.437,.816),softcast*.41);
        p=mix(p,vec3(.792,.757,.883),skin*ss(.71,.582,uv.y)*ss(.037,.008,abs(uv.x-.497))*.52);
        p+=vec3(.18,.21,.2)*skin*ss(.85,.97,value);
        p+=vec3(.036,.054,.088)*g.r;
        p=mix(p,vec3(.91,.97,1.),.75*edge);
    }else{
        vec3 shade=mix(vec3(.21,.32,.634),vec3(.698,.77,.954),ss(.447,.799,value+.21*impasto));
        vec3 white=mix(vec3(.994,.965,.954),vec3(.881,.955,1.),ss(.29,.67,uv.y+.176*impasto));
        float mask=ss(.762,1.025,value+.113*impasto);
        p=mix(shade,white,mask);
        p=mix(p,vec3(.45,.616,.908),float(cel==1)*.17);
        float nearFold=ss(.462,.58,uv.y)*ss(.868,.573,uv.y);
        float underside=float(cel==4||cel==3)*ss(.906,.56,value)*(.39+.61*nearFold);
        p=mix(p,vec3(.135,.27,.618),.36*underside);
        if(cel==5)p=mix(p,vec3(.211,.35,.722),ss(.795,.44,value)*.39);
        p+=vec3(.089,.06,.05)*impasto+.024*(g.r-.45);
        p=mix(p,light,.64*edge);
        p+=vec3(.013,.028,.039)*flare;
        p+=vec3(.08,.017,.032)*ss(.0,.12,abs(uv.x-.51))*ss(.09,.0,abs(uv.y-.393+impasto*.079));
    }
    color=vec4(p*rgba.a,rgba.a);
}
