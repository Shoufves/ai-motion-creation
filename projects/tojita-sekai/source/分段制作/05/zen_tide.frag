#version 330
//ink
uniform vec4 phase;
in vec3 coord;
flat in vec3 line;
out vec4 color;
void main(){
    float u=coord.x,v=coord.y;
    float a=line.x,b=line.y,c=line.z;
    vec4 coat=texture(foil,vec2(u+a,.35*v+c));
    if(abs(u)>.4+.45*c+.18*coat.g)discard;
    vec3 bright=phase.x==0.?mint:phase.x==1.?cherry:silk;
    vec3 tint=phase.x==0.?cobalt:phase.x==1.?poppy:jade;
    vec3 col=b>.65?ice:b>.31?tint:bright;
    if(a>.73) {
        float y=v+.14*coat.g;
        col=mix(ink,cobalt,coat.b);
        if(y<.35)col=bright;
        if(y>.43+.21*coat.r)col=ice;
        if(y>.72)col=tint;
        if(y>.87)col=midnight;
    }
    if(b>.91){
        float s=dash(vec2(2.*fract(u*6.)-1.,v*2.-1.));
        if(s>1.)discard;
        col=s>.82?bright:s>.56?midnight:ice;
    }else if(a<.36&&fract(u*(25.+13.*a))<.51)discard;
    color=vec4(col,1.);
}
