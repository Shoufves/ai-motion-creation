#version 330
//ink
in vec2 local;
flat in vec4 edge;
uniform vec4 beat;
out vec4 color;
void main(){
    float x=local.x,y=local.y;
    vec4 wood=texture(foil,vec2(x*1.3,y*.2+edge.w*.06));
    float m=texture(marble,vec2(x,y*.32+.32)).r;
    float h=.24*wood.b+.43*wood.r+.27*m;
    if(x<h*.47 || x>.73+.38*h)discard;
    if(edge.x<.31&&fract(x*58.)<.4)discard;
    vec3 dye=mod(beat.x,2.)>.5?poppy:mint;
    vec3 col=edge.z>.67?ice:edge.z>.31?dye:cobalt;
    if(edge.y>.71){
        if(y>.24+h*.29)col=mix(ink,cobalt,h+.17);
        if(y>.49&&y<.63)col=mix(cherry,dye,h);
        if(y>.67)col=dye;
        if(y>.92 || abs(y-.22)<.036)col=ice;
        if(h>.68)col=ice;
        if(edge.x>.63&&y>.16&&y<.86)discard;
    }
    color=vec4(col,1.);
}
