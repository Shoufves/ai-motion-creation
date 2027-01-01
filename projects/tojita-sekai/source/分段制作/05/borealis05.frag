#version 330
//sky05
uniform int page,layer;
uniform vec4 ride,wave;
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
    vec3 c;
    vec3 low=ink;
    vec3 middle=blue;
    vec3 high=leaf;
    if(seeds.x>.66){middle=vec3(.21,.046,.664);high=rose;}
    if(seeds.x<.26){middle=vec3(.016,.529,.755);high=vec3(.56,.897,.998);}
    if(layer==0){
        float fork=ss(.42,.56,n);
        if(h>.102+(.61*n+.28*g.b)*r)discard;
        if(h<.064+.06*g.g-.032*a.g)discard;
        if(h>.208&&n<.266+.6*h)discard;
        float core0=ss(.31,.08,h);
        float t=.38*l+.77*n-.79*h;
        c=lith(t,low,middle,high,ice);
        c=mix(c,high,ss(.24,.14,h)*.7);
        c=mix(c,ice,ss(.129,.088,h));
        c+=.17*(v.r-.45);
        if(page==3){
            float line=.25+.14*g.b-.13*a.r;
            c=mix(c,blue,ss(.007,.04,h-line)*.51);
            c=mix(c,sun,ss(.019,.005,abs(h-line)));
        }
    }else{
        if(h>r*(.83+.18*n)||h<.067)discard;
        c=layer==1?lith(.32*n+.58*l,ink,middle,high,ice):seeds.z<.42?high:ice;
        c=mix(c,ice,ss(.197,.12,h));
    }
    color=vec4(mix(c,blue,.67*ss(27.,74.,1./gl_FragCoord.w)),1.);
}
