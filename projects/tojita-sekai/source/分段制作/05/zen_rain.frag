#version 330
//ink
in vec2 pos;
flat in vec4 detail;
out vec4 color;
void main(){
    float i=detail.x;
    vec2 p=pos;
    if(i<.135){
        if (dash(p)>1.)discard;
    } else if(abs(p.y)>.51-.44*p.x) discard;
    vec3 c=detail.y>.87?poppy:(detail.y>.64?mint:ice);
    if(detail.w>.009) {
        if (i>.135 && p.y<-.36)c=cobalt;
        if(abs(p.y)<.24)c=ice;
    }
    color=vec4(c,1.);
}
