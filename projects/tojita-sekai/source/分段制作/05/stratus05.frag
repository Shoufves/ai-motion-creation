#version 330
//sky05
uniform vec4 cam,ride;
uniform sampler2D frost;
uniform int page;
in vec2 screen;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    float t=ride.y;
    vec2 uv=p*.219+vec2(.47,.51-.14*t);
    vec4 a=texture(filament,uv),g=texture(paint,.81*uv+.3);
    float k=.46*a.g+.32*a.a+.13*g.g+.31*g.r;
    float h=p.y+.116*p.x+.14*sq(p.x)-.26*(a.b-.41);
    vec3 c=deepPrint(p,t,.03);
    vec3 vapour=mix(orchid(.13+.75*k),glacier(k),ss(-.6,.54,p.x));
    float ribbon=h-.08*cos(4.*p.x+t)-.17*(g.g-.5);
    c=mix(c,vapour,ss(.64,.041,abs(ribbon))*ss(.15,.79,k));
    c+=vec3(.14,.44,.71)*exp(-5.7*abs(ribbon))*k;
    float n=.109+.016*ride.z-.089*t;
    float up=1.-.77*ride.w*ride.w;
    vec2 jewel=p*up;
    c=mix(c,ice,ss(.008,.0,abs(ribbon))*.61);
    float d=length(jewel)/n;
    float i=dot(jewel,vec2(.65,.72))/n;
    vec4 gr=texture(paint,jewel*2.33-.029*ride.z);
    float e=gr.r*.37+.16*gr.b+.24*gr.g+.25*gr.a;
    float sight=ss(.79,.15,i+.44*(e-.45));
    vec3 cold=glacier(.18+.33*e+.11*i);
    vec3 ember=lith(.44*e+.22*d+.36,blue,leaf,pale,ice);
    vec3 shade=mix(cold,ember,ss(.86,.95,d-.27*i+.24*(e-.48)));
    c=mix(c,shade,ss(1.03,.99,d));
    c=mix(c,ice,ss(.056,.011,abs(d-.994))*sight);
    c=mix(c,ice,ss(.026,.006,abs(jewel.x*.61+jewel.y+.013*sin(jewel.x*18.)))*ss(1.34,.35,d)*ride.w);
    c+=vec3(.08,.27,.36)*exp(-abs(d-1.)*3.5)*sight;
    color=vec4(c,1.);
}
