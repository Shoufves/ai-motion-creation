#version 330
//sky05
uniform vec4 cam,ride,wave;
uniform sampler2D bolt;
uniform int page;
in vec2 screen;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    float t=ride.y;
    vec2 uv=p/(1.+.008*ride.x)*vec2(.27,.36)+vec2(.49,.41+.044*t);
    vec4 a=texture(paint,uv),g=texture(filament,uv+.001*ride.x);
    vec4 b=texture(bolt,vec2(uv.x,1.-uv.y)+.011*a.rg);
    float w=.57*g.g+.22*g.a+.34*a.b+.21*g.b;
    float d=p.x-.24*p.y+.27*sin(p.y*2.72)+.64*(a.r-.55);
    float arc=abs(d);
    vec3 c=deepPrint(p,.23*ride.x,-1.);
    if(page==5){
        vec3 plasma=lith(w,ink,vec3(.38,.038,.58),rose,vec3(1.,.967,.662));
        c=mix(c,plasma,ss(1.83,.31,arc));
        c+=vec3(.86,.42,.16)*exp(-1.73*arc)*(.6+w*.6);
        c+=vec3(.47,.82,.82)*exp(-5.74*length(p));
        c=mix(c,ice,b.a*ss(.36,.76,b.r+wave.x*.44));
    }else if(page==6){
        vec3 nebula=lith(w,ink,vec3(.11,.022,.42),violet,rose);
        c=mix(c,nebula,ss(1.29,.17,arc)*.69);
        c=mix(c,mix(leaf,ice,b.r),b.a*ss(b.g-.08,b.g,t*1.17));
        c+=vec3(.46,.67,.68)*exp(-5.*length(p));
    }else{
        float l=length(p);
        c=lith(.34*w+.165*l,ice,pale,vec3(.447,.758,1.),azure);
        c=mix(c,ice,ss(.66,.18,arc));
        c=mix(c,mix(blue,azure,b.r),b.a*.81);
        vec2 sh=p;
        sh.x+=.157*sh.y;
        float edge=sh.x-.15*sh.y*sh.y+.12*(g.b-.48);
        c=mix(c,ink,ss(.142,.01,abs(edge))*ss(1.1,.02,l)*ss(.39,.94,t));
    }
    color=vec4(c,1.);
}
