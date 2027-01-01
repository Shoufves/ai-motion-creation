#version 330
//sky05
uniform vec4 cam,ride;
uniform int page;
in vec2 screen;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy)/cam.w;
    float t=ride.y;
    vec2 tc=rot(.33+t*.09)*p*vec2(.263,.31)+vec2(.47,.52-.00045*ride.x);
    vec4 g=texture(paint,tc),v=texture(filament,tc+.22);
    float jet=abs(p.x+.223*sin(p.y*3.)-.115*(g.b-.5)+.019);
    vec3 c=deepPrint(p,ride.x*.18,-1.);
    float valley=g.b*.36+.28*v.g+.18*g.r+.35*v.a;
    vec3 lapis=glacier(.35+.36*valley+.23*g.g);
    vec3 sky=mix(vec3(.182,.679,1.),blue,ss(-.38,.29,p.y+.28*g.b));
    sky=mix(sky,c,ss(-.79,.13,p.y-.54+1.21*t));
    sky=mix(sky,lapis,ss(.6,.018,jet)*ss(.37,.88,valley+.19*g.a));
    float r=length(p);
    sky+=vec3(.25,.62,.85)*exp(-6.*r);
    sky=mix(sky,ice,.64*ss(.12,.0,jet)*ss(.58,.97,g.g+.4*v.r));
    float size=.2+.08*sin(t*12.)+.27*ss(.64,1.,t);
    if(page==0){
        float step0=ss(.08,.4,t)*ss(.81,.69,t);
        float m=ss(.53,.94,t);
        vec2 d=rot(-.06+cam.z)*(screen-cam.xy);
        d.x+=.86*m*d.y+.17*step0;
        d.y=d.y/(1.+4.*m);
        vec3 k=core(d,sky,size*(1.14-.89*step0),.03,.18+.76*step0);
        sky=mix(sky,k,1.-ss(.14,.36,t)*ss(.83,.73,t));
        sky=mix(sky,orchid(.53+g.b*.39),m*ss(.16,.02,abs(d.x+.025+.083*g.g)));
    }
    color=vec4(sky,1.);
}
