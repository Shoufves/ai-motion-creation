#version 330
//sky05
in vec3 grain;
in vec4 paper;
uniform vec4 jet;
uniform int layer;
uniform float side;
out vec4 color;
void main(){
    float z=1./gl_FragCoord.w;
    vec2 p=grain.xy;
    vec4 a=texture(foil,p*vec2(1.7,3.2));
    vec4 m=texture(paint,p+.093*a.rg);
    vec4 b=texture(filament,p*vec2(1.47,4.1)+.16*m.rb);
    vec4 c=texture(foil,p*vec2(4.3,11.2)+.22*m.rg);
    float q=paper.x;
    float h=.43*a.b+.28*m.r+.31*c.g+.23*(b.a-.44)+.23*sin(8.*q-.67);
    float froth=h+.4*paper.y+.18*(1.-ss(.07,.19,q));
    vec3 body=glacier(h);
    body=mix(body,side>0.?beryl(h+.13):orchid(h+.09),ss(.89,.96,q)*.92+.42*ss(.15,.07,abs(q-.58-.07*paper.z)));
    body=mix(body,ice,ss(.81,.93,froth));
    if(layer==0 && q>.91+.095*m.g+.048*c.b)discard;
    if(layer==1){
        if(h<.08+.17*paper.z)discard;
        body=paper.z>.88?(side>0.?leaf:rose):paper.z>.31?ice:blue;
        body=mix(body,glacier(h),.3*ss(.8,.08,h));
    }
    if(layer==2)body=paper.z>.96?rose:ice;
    body=mix(body,pale,.74*ss(7.,33.,z));
    body=mix(body,blue,.64*ss(24.,70.,z));
    if(jet.w>.0){
        vec3 light=mix(glacier(.81*h),ice,ss(.31,.56,h+.35*q));
        body=mix(body,light,jet.w*.82);
    }
    color=vec4(body,1.);
}
