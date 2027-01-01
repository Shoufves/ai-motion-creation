#version 330
//ink
in vec3 uvw;
flat in vec3 kind;
out vec4 color;
void main(){
    float u=uvw.x,v=uvw.y;
    if(uvw.z>27.)discard;
    float n=kind.x,rib=kind.y;
    float w=texture(foil,vec2(u*1.91,v*.24)+.036*n).r;
    float t=v+.047*(w-.41);
    vec3 accent=mod(n,3.)==0.?ink:mod(n,3.)==1.?mix(jade,silk,.48):cobalt;
    vec3 c=ice;
    if(rib==0.){
        if(t<.67)c=cobalt;
        if(t<.36)c=accent;
        if(t<.11)c=ice;
        if(abs(t-.43)<.041)c=ice;
    }else if(rib==1.){
        c=t<.41?cobalt:ice;
    }else {
        c=mod(n,3.)==1.?mint:ice;
        if(fract(24.*u)<.34)c=ink;
    }
    color=vec4(c+.034*(w-.36),1.);
}
