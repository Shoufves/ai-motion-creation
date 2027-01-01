#version 330
//sky05
in vec2 st;
uniform vec4 stand;
uniform int cel;
out vec2 uv;
void main(){
    uv=st;
    vec2 p=st*vec2(1920.,1080.);
    if(cel>=3&&cel<=5){
        float k=ss(476.,754.,p.y);
        float mid=ss(594.,895.,p.x)*ss(1096.,905.,p.x);
        float rise=ss(640.,1100.,p.y)*ss(984.,1190.,p.x);
        p.y-=k*(43.+28.*mid)+59.*rise;
        p.x+=k*(55.*ss(834.,1031.,p.x)-29.*ss(908.,756.,p.x));
    }
    float t=stand.w;
    float u=p.x-960.;
    float y=p.y;
    float end=ss(455.,942.,y);
    float tip=ss(96.,531.,abs(u));
    float flutter=ss(72.,391.,-u);
    float sweep=ss(441.,722.,y);
    float wind=1.65*t-.0083*u-.006*y;
    float lift=sin(wind)+.33*sin(.82*wind+1.7*t+.015*y);
    float light=sin(1.93*t-.013*u+.008*y);
    float slip=.78*sin(1.61*t-.0093*y+.004*u)+.54*cos(2.48*t-.008*y-.016*u);
    float gust=ss(417.,646.,y);
    float front=cel==3?.85:1.;
    if(cel==6){
        slip=.61*sin(1.74*t-.008*y-1.27)+.21*light;
        u+=26.*ss(469.,710.,y);
    }
    float tail=ss(457.,887.,y);
    float far=cel==1?1.12:1.;
    u=u*(.885+.04*tip)+20.*tip+tail*(18.*slip+19.)*front+14.*flutter*gust*light;
    y=y+39.*ss(615.,303.,y)+14.*sweep+8.*end;
    y+=tip*gust*far*(26.*lift+12.*flutter*light)+11.*tail*slip*front;
    vec2 v=vec2(u,y-1080.)*stand.z+stand.xy;
    gl_Position=vec4(v.x/960.-1.,1.-v.y/540.,0.,1.);
}
