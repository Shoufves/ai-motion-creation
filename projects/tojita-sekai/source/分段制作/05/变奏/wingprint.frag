#version 330
//sky05
//paper
in vec3 grid;
flat in vec3 detail;
uniform vec4 ride;
uniform sampler2D bolt,fern;
out vec4 color;
void main(){
    float i=detail.x,k=grid.x,t=grid.y;
    if(detail.y<.005)discard;
    vec2 p=grid.xy;
    vec4 grain=texture(foil,vec2(t*.59,k*2.3)+.19*i);
    vec4 b=texture(filament,p*vec2(1.5,.53)+vec2(.57,.31*i));
    vec4 a=texture(paint,p*vec2(3.2,.73)+b.rb*.09);
    float veins=k+.015*sin(k*27.+3.1*t)+.019*t*k+.007*grain.r;
    float h=sin(veins*155.)*.5+.5;
    float wire=sin(veins*637.+.7*t)*.5+.5;
    float f0=sin(veins*76.+.53*t);
    float s=.48*b.g+.23*grain.g+.28*a.r+.11*grain.a;
    float q=t+.039*(grain.r-.46);
    if(q>.98+.032*a.g)discard;
    vec3 accent=i==1.||i==3.?signal:copper;
    vec3 paper=lightroom(grid.xy);
    vec3 body=mix(Prussian,blue,s+.22*h);
    if(i==1.||i==2.)body=mix(fog,milk,.34+.58*s);
    if(i==3.)body=lith(.39+.63*s,Prussian,blue,azure,milk);
    if(i==4.)body=mix(ice,fog,s);
    if(q<.29+.096*f0)body=Prussian;
    if(s+.17*h+.05*wire>.78)body=mix(body,paper,.67);
    if(wire>.84&&t>.21)body=mix(body,dusk,.59);
    if(h>.96&&t>.11+.09*grain.r)body=paper;
    if(f0>.8&&t>.84-.37*s)body=mix(accent,paper,ss(.54,.84,s));
    if(q>.93)body=accent;
    if(q>.962)body=Prussian;
    if(abs(k-.5)>.493)body=milk;
    if(k>.74&&k<.851)body=mix(body,blue,pin(p,.31)*.74);
    if(t<.35&&s<.42)body=ink;
    if(i==4.&&t<.81)body=paper;
    if(i==0.&&ride.z>4.21&&s>.45&&h>.37)body=milk;
    color=vec4(body,1.);
}
