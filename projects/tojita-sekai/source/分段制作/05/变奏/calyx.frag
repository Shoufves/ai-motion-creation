#version 330
//sky05
//paper
in vec4 uv;
flat in vec3 identity;
uniform vec4 ride,wave;
uniform int layer,page;
uniform float side;
out vec4 color;
void main(){
    vec2 tc=vec2(uv.w*.054+.24*side,uv.z*2.36+identity.x);
    vec4 a=texture(foil,tc*.72),b=texture(filament,tc+.11*a.gb),g=texture(paint,tc+.56);
    float x=uv.x,y=uv.z,edge=sin(PI*x);
    float s=.39*a.r+.22*a.a+.42*b.r+.24*g.r;
    float shape=.96*edge-.26*sq(2.*y-1.)+.41*(s-.6);
    if(shape<.11||y<.024+.056*a.a||y>.92+.06*b.a)discard;
    float w=s+.1*sin(47.*y+2.86*x+2.28*b.r);
    vec3 pigment=side>.0?copper:signal;
    vec3 col=chalk(w-.06);
    float folded=x-.51+.27*y+.16*(b.g-.4);
    col=mix(col,glacier(.18+.46*s),ss(.03,-.047,folded)*ss(.21,.7,w));
    if(abs(folded)<.043)col=milk;
    if(abs(folded-.09)<.028)col=pigment;
    if(shape<.19)col=Prussian;
    if(shape<.147)col=milk;
    if(layer==1){
        if(abs(uv.y-.51)>.16*edge||gl_FragCoord.w>1.62)discard;
        col=identity.y>.69?mix(pigment,milk,.26*s):identity.y>.16?milk:blue;
    }
    if(page==3&&layer==0)col=w>.66?milk:w>.55?fog:Prussian;
    color=vec4(mix(col,milk,ss(16.,48.,1./gl_FragCoord.w)*.87),1.);
}
