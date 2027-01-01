#version 330
//common
uniform vec4 turns;
in vec3 W;
in vec2 tex;
out vec4 color;
void main(){
    vec3 n=normalize(cross(dFdx(W),dFdy(W)));
    vec3 d=normalize(W-vec3(0.,0.,4.));
    vec3 ray=reflect(d,n);
    vec2 surface=vec2(.5,.49)+vec2(ray.x,-ray.y)*.46;
    vec2 uv=vec2(.5)+W.xy/(1.-W.z*.25)*vec2(.28125,.5);
    float p=tex.y;
    float r=fract(tex.x*7.);
    float E=min(r,1.-r);
    vec4 l=texture(foil,vec2(.8*p,.37*tex.x));
    vec3 light=texture(bay,surface).rgb;
    float stone=texture(city,surface).r;
    float depth=abs(dot(n,d));
    vec2 sampleAt=vec2(.5)+(.51+.18*depth)*(uv-.5)+.22*ray.xy;
    sampleAt=sampleAt*.87+.064;
    vec3 view0=texture(art,sampleAt).rgb;
    view0.r=texture(art,sampleAt-.019*ray.xy).r;
    view0.g=texture(art,sampleAt+.014*ray.xy).g;
    vec3 plate=mix(night,sky,stone);
    float glare=ray.y+.28*ray.z+.012*l.g;
    plate=mix(plate,light,ramp(-.54,.16,glare));
    if(glare<-.61)plate=mix(mint,sky,l.r);
    if(glare>.29)plate=mix(steel,night,stone);
    if(glare>.46)plate=mix(pearl,white,l.a);
    if(glare>.87)plate=mix(rose,white,l.g);
    vec3 inkline=mix(mint,white,turns.w);
    if(E<.083&&turns.w>.5)plate=rose;
    vec3 c=mix(plate,view0,.33+.33*depth);
    if(E<.029)c=mix(inkline,white,l.g);
    if(E<.008)c=white;
    if(phase==1)c=mix(night,mix(inkline,white,ramp(.76,.85,c.g)),ramp(.37,.44,c.g));
    if(phase==2)c=mix(ink,white,ramp(.52,.59,c.b));
    c+=.042*(l.g-.45);
    color=vec4(c,1.);
}
