#version 330
//ink
in vec3 mat;
flat in vec3 index0;
out vec4 color;
void main(){
    float i=index0.x,tier=index0.y,side=index0.z;
    float u=mat.x,v=mat.y,d=mat.z;
    if(d>52.)discard;
    vec4 grain=texture(foil,mat.xy*vec2(2.23,.31)+tier*.114);
    float bar=fract(21.*u+.17*tier);
    vec3 mainInk=side<0.?cobalt:ice;
    vec3 c=mainInk;
    if(i<1.){
        c=v<.48?midnight:ice;
    }else if(i<2.){
        c=side<.0?cobalt:ice;
    }else if(i<3.){
        c=mod(tier,2.)==1.&&side>.0?mint:ice;
        if(bar<.4)discard;
    }else if(i<4.){
        c=ice;
    }else{
        if(u<.21||u>.9)discard;
        if(v<.13||v>.83)c=ice;
        else if(v>.28&&v<.77&&bar>.21)discard;
        else c=side<.0?cobalt:ice;
    }
    color=vec4(mix(c,c.g>.61?ice:cobalt,.56*smoothstep(14.,40.,d))+.037*(grain.r-.46),1.);
}
