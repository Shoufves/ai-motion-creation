const vec3 china=vec3(.987,.984,.955), milk=vec3(.963,.989,1.);
const vec3 fog=vec3(.796,.888,.972), dusk=vec3(.249,.551,.935);
const vec3 Prussian=vec3(.019,.122,.468),signal=vec3(1.,.195,.432), copper=vec3(.083,.846,.699);
vec3 chalk(float x){
    return mix(mix(Prussian,dusk,ss(.04,.38,x)),mix(fog,milk,ss(.48,.91,x)),ss(.24,.53,x));
}
vec3 lightroom(vec2 q){
    vec4 a=texture(paint,.37*q),b=texture(filament,.24*q);
    float paper=.029*(a.r-.45)+.022*(b.a-.36)+.009*(a.g-.43);
    return mix(vec3(.877,.936,.99),china,ss(-1.,1.,.6*q.x+q.y+.55*(a.r-.39)))+paper;
}
float pin(vec2 uv,float value){
    vec2 tile=fract(rot(-.42)*uv*68.)-.5;
    return ss(value+.073,value-.048,length(tile));
}
