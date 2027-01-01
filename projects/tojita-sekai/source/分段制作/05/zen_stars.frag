#version 330
//ink
uniform int group;
in vec2 texel;
flat in vec4 code;
in float distance0;
out vec4 color;
void main(){
    vec2 p=texel;
    float q=code.y;
    vec3 accent=code.x>.5?mint:poppy;
    vec3 pal=code.x>.5?cobalt:cherry;
    vec3 col=q>.76?accent:q>.37?ice:pal;
    if(group==0){
        if(code.z<.34&&fract(texel.x*78.)>.52)discard;
        col=mix(accent,ice,q);
    }
    if(group==1){
        if(abs(p.x)+abs(p.y)>.95)discard;
        if(code.w<.16)col=ink;
    }
    if(group==2){
        float r=dash(p);
        if (r>1.)discard;
        col=q>.78?accent:q>.34?ice:pal;
        if (r<.72&&code.w>.58)col=ice;
        if (r<.5&&code.w>.79)col=midnight;
        if (r<.34&&code.w>.86)col=accent;
    }
    if(group==3){
        float s=abs(p.y)+.86*abs(p.x-.13);
        if(s>.94)discard;
        if(code.w<.29&&s<.71)discard;
        if(s<.77)col=mix(ice,accent,.16);
        if(s<.48&&code.z>.55)col=accent;
        if(s<.32&&code.z>.73) col=midnight;
    }
    if(mode==6&&code.w<.29)col=mix(cobalt,ink,q);
    color=vec4(col,1.);
}
