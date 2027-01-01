#version 330
in vec3 normal,pt,eye;
in vec2 uv;
in float id,accent;
uniform float flight, light;
uniform sampler2D district,grain,gallery,veil,facade;
uniform mat4 view;
out vec4 frag;
const vec3 ink=vec3(.023,.04,.151),jade=vec3(.048,.947,.787),rose=vec3(1.,.115,.32),ivory=vec3(.987,.999,.983);
const vec3 ultramarine=vec3(.062,.229,.73),cyan=vec3(.18,.717,1.);
void main(){
    vec3 n=normalize(normal);
    vec3 v=normalize(transpose(mat3(view))*eye);
    float ir=abs(dot(n,v));
    float x=dot(n,normalize(vec3(-.42,.76,.51)))*.5+.5;
    vec3 r=reflect(v,n);
    vec3 lac=texture(grain,clamp(.5+.5*r.xy,0.,1.)).rgb;
    vec3 high=accent<.38?jade:accent<.72?rose:cyan;
    vec2 a=vec2(.06*pt.x-.051*pt.z,.088*pt.y+.039*pt.x);
    float pat=texture(district,abs(2.*fract(a)-1.)).r;
    float stamp=texture(gallery,uv).r;
    float tone=x*.48+.36*lac.r+.32*pat;
    vec3 c=mix(ink,ultramarine,smoothstep(.34,.46,tone));
    c=mix(c,high,smoothstep(.63,.681,tone));
    c=mix(c,ivory,smoothstep(.82,.93,tone));
    if(id<.5){
        c=mix(c,mix(ink,ivory,stamp),.22+.53*(1.-smoothstep(.64,.73,uv.y)));
        if(abs(sin(uv.x*46.3))>.94)c=ivory;
        if(ir<.16)c=ink;
    }else if(id<1.5){
        c=mix(c,ink,.29);
        c=mix(c,ivory,pow(max(0.,r.y),9.));
        if(ir<.21)c=jade;
    }else if(id<2.5){
        c=mix(high,ivory,smoothstep(.51,.63,ir+.36*pat));
        if(ir<.19)c=ink;
    }else if(id<3.5){
        c=mix(ink,ivory,.14*lac.g+.82*smoothstep(.22,.54,pat));
        if(uv.x<.031||uv.y<.028||uv.y>.98)c=high;
    }else if(id<4.5){
        vec4 m=texture(veil,uv);
        if(m.a<.43)discard;
        high=accent<.55?rose:jade;
        float y=.81*m.r+.37*x-.13;
        c=mix(ink,high,smoothstep(.18,.49,y));
        c=mix(c,ivory,smoothstep(.5,.9,y));
        if(ir<.124)c=ink;
    }else{
        vec4 m=texture(facade,uv);
        if(m.a<.4)discard;
        c=mix(ink,ivory,m.r);
    }
    float trace=abs(pt.z+flight+12.-.15*pt.y);
    c=mix(c,high,.48*light*(1.-smoothstep(.0,2.1,trace)));
    float fog=smoothstep(7.,58.,-eye.z);
    c=mix(c,mix(cyan,ivory,.43+.52*smoothstep(-4.,18.,pt.y)),.86*fog);
    frag=vec4(c,1.);
}
