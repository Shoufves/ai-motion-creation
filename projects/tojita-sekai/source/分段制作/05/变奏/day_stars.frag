#version 330
//ink
uniform int group;
in vec2 texel;
flat in vec4 code;
in float distance0;
out vec4 color;
void main(){
    float q=code.y;
    vec3 accent=code.x>.5?mint:poppy;
    vec3 c=mix(ink,cobalt,q);
    if(group==0){
        if(code.z<.32&&fract(texel.x*78.)>.43)discard;
        c=q>.71?accent:q>.35?ice:cobalt;
    }
    if(group==1){
        if(abs(texel.x)+abs(texel.y)>.95)discard;
        if(code.w<.69)c=ice;
    }
    if(group==2){
        float r=dash(texel);
        if (r>1.)discard;
        if(r<.72)c=ice;
        if(r<.43&&code.w>.41)c=accent;
        if(r<.37&&code.w>.68)c=midnight;
    }
    if(group==3){
        float s=abs(texel.y)+.86*abs(texel.x-.13);
        if(s>.94||code.w<.29&&s<.71)discard;
        if(s<.77)c=mix(ice,accent,.17);
        if(s<.48&&code.z>.55)c=accent;
    }
    color=vec4(mix(c,silk,.54*smoothstep(37.,96.,distance0)),1.);
}
