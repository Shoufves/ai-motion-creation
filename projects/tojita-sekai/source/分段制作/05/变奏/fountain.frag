#version 330
//sky05
//paper
uniform int layer;
uniform vec4 ride;
in vec3 uv;
flat in vec3 seeds;
out vec4 color;
void main(){
    vec2 p=uv.xy;
    vec4 a=texture(foil,p.yx*vec2(.63,3.14)+seeds.xy);
    vec4 g=texture(paint,p*vec2(3.12,.46)+seeds.z);
    vec4 v=texture(filament,p*vec2(5.13,.43)+vec2(seeds.z,.36*seeds.x));
    float n=.45*a.r+.29*a.a+.32*a.g+.21*g.b;
    float l=.36*g.b+.28*v.r+.22*v.g+.27*a.b+.28;
    float h=uv.y+.071*(n-.51);
    float r=sin(uv.x*PI);
    if(r<.22+.26*(g.b-.5))discard;
    float k=floor(ride.w+.14);
    vec3 accent=seeds.x>.68?signal:copper;
    vec3 c=chalk(.38*n+.44*l);
    if(layer==0){
        if(h>.112+(.73*n+.28*g.b)*r||h<.064+.06*g.g-.032*a.g)discard;
        float t=.38*l+.77*n-.69*h;
        c=mix(glacier(t-.21),chalk(t+.25),ss(.33,.09,h));
        if((k==1.||k==3.)&&t<.67)c=Prussian;
        if(h>.38&&k>2.)c=mix(milk,c,.31);
        if(h<.174+.036*g.g)c=accent;
        if(h<.106)c=milk;
    }else{
        if(h>r*(.83+.18*n)||h<.067)discard;
        c=layer==1?chalk(.12+.41*n+.31*l):seeds.z<.27?accent:blue;
        if(h<.16)c=milk;
    }
    color=vec4(mix(c,fog,.71*ss(14.,62.,1./gl_FragCoord.w)),1.);
}
