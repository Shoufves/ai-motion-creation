#version 330
//sky05
uniform sampler2D portrait;
uniform int kind;
in vec2 uv;
out vec4 color;
void main(){
    vec4 rgba=texture(portrait,uv,-.46);
    if(kind==2){
        vec2 point=uv*vec2(1536.,1024.);
        float boundary=423.+35.*ss(69.,132.,abs(point.x-730.));
        boundary+=ss(952.,1005.,point.x)*47.;
        if(point.y<boundary||point.x>1016.+.31*(point.y-685.)*ss(690.,716.,point.y))discard;
    }
    if(rgba.a<.027)discard;
    vec3 p=rgba.rgb/max(rgba.a,.004);
    vec4 a=texture(paint,uv*1.65);
    vec4 g=texture(filament,uv*1.86+.03);
    float brush=.63*a.r+.37*a.a+.35*g.g-.61;
    float v=dot(p,vec3(.25,.52,.23));
    float edge=1.-texture(portrait,uv+vec2(.00124,-.003)).a;
    float silk=ss(.32,.54,v);
    float skin=ss(.0,.057,p.r-p.g)*ss(.34,.472,uv.y)*ss(.83,.65,uv.x);
    float hair=kind==0?max(ss(.406,.316,uv.y),ss(.50,.54,uv.x)*ss(.513,.459,uv.y)):ss(.454,.362,uv.y);
    skin*=1.-hair;
    float shade=ss(.44,.79,v+.17*brush);
    vec3 silver=mix(vec3(.26,.371,.674),vec3(.719,.801,.982),shade);
    vec3 ivory=mix(vec3(1.,.971,.976),vec3(.866,.953,1.),ss(.16,.58,uv.y+.148*brush));
    silver=mix(silver,ivory,ss(.711,.941,v+.094*brush));
    vec3 back=mix(vec3(.397,.492,.737),vec3(1.,.923,.956),ss(.458,.871,v+.092*brush));
    float spine=ss(.479,.538,uv.y)*ss(.644,.604,uv.y)*ss(.102,.071,abs(uv.x-.479));
    float arm=ss(.51,.60,uv.y)*ss(.682,.639,uv.y)*ss(.051,.018,abs(abs(uv.x-.478)-.102));
    if(kind>=1)back=mix(back,vec3(.936,.871,.925),.28*max(spine,arm));
    if(kind>=1)skin=max(skin,.56*max(arm,spine));
    vec3 cloth=mix(vec3(.012,.038,.132),vec3(.31,.414,.688),ss(.113,.445,v+.134*brush));
    vec3 pink=mix(vec3(.186,.132,.271),vec3(.797,.614,.762),ss(.201,.675,v+.08*brush));
    vec3 body=mix(cloth,mix(silver,back,skin),silk);
    body=mix(body,pink,ss(.886,.92,uv.y)*ss(.033,.108,p.r-p.g));
    body+=vec3(.022,.032,.05)*(g.r-.27)+.037*brush;
    body=mix(body,vec3(.981,.988,1.),.77*edge);
    float alpha=clamp((rgba.a-.019)/.959,0.,1.);
    color=vec4(body*alpha,alpha);
}
