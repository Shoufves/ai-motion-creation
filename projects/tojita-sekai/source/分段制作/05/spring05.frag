#version 330
//sky05
uniform vec4 ride,cam,wave;
uniform int page;
in vec2 screen;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    vec2 q=p/(1.+.0034*ride.x);
    vec2 st=q*vec2(.207,.248)+vec2(.5,.44);
    vec4 g=texture(filament,st);
    vec4 a=texture(paint,st*1.31);
    vec4 v=texture(foil,st*vec2(2.4,1.8)+a.br*.14);
    float w=.51*g.r+.23*g.g+.28*g.a+.15*v.g;
    vec3 c=deepPrint(p,.04*ride.x,-1.);
    float rise=ride.y;
    float x=q.x+.384*q.y+.32*sin(2.99*q.y+.49)+.22*(g.r-.6);
    float d=abs(x-.17);
    float r=length(p);
    if(page==2){
        float curve=q.y-.23*q.x-.18*sq(q.x)+.21*(a.g-.61)+.08*(v.g-.5);
        float k=abs(curve);
        vec3 haze=lith(w,blue,violet,vec3(.90,.436,1.),ice);
        c=mix(c,haze,.96*ss(1.17,.0,k)*ss(.02,.77,w));
        c+=vec3(.43,.36,.53)*exp(-k*4.);
        c=mix(c,ice,ss(.021,.0,k)*ss(.39,.91,w));
        c+=vec3(.95,.92,.74)*exp(-r*3.3);
    }else{
        float edge=abs(q.x-.42*q.y);
        vec3 veil=lith(w,ink,blue,vec3(.088,.813,.98),ice);
        c=mix(c,veil,ss(1.1,.095,d)*ss(.11,.77,w)*.91);
        float line=q.y-.332*q.x-.031+.064*sq(q.x)+.086*(g.b-.41);
        c=mix(c,mix(rose,sun,g.r),ss(.14,.031,abs(line))*ss(.42,.79,w));
        c+=vec3(.57,.34,.56)*exp(-5.*abs(line));
        c+=vec3(.42,.69,.93)*exp(-4.*r);
    }
    color=vec4(c,1.);
}
