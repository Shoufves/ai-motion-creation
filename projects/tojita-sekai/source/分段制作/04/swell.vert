#version 330
//common
layout(location=0)in vec2 st;
out vec4 web;
out vec3 world;
out vec3 normal;
out vec3 stamp;
uniform vec4 map,wind,inkpot,comb;
const float pi=3.14159265;
float hash(float n){return fract(sin(n*7.45+19.7)*1918.36);}
float bell(float x){return exp(-x*x);}
// A curling sheet. The windward lip leads, while the foot is still held at sea level.
vec3 face(vec2 coordinates){
    float u=coordinates.x,v=coordinates.y;
    float x=u*8.-4.;
    x+=sign(x)*9.*pow(abs(x)*.25,10.);
    float d=x-wind.x;
    float surge=bell((d-.1)/.86);
    float panel=bell((d-1.16)/1.18);
    float back=bell((d+1.58)/.43);
    float elev=(1.64*surge+.48*panel+.17*back+.13+.084*sin(5.*d+.47))*wind.y;
    float z=wind.w+.34*sin(1.41*d+.31)*v+.08*d+.49*v*v*surge;
    float lift=wind.z*surge;
    float curled=v*1.81;
    float Y=-.71+elev*sin(curled)*(.93+.09*lift)+.13*panel*v;
    float X=x+.09*v-(.37+lift*.76)*v*v*v*surge+.39*v*panel;
    X-=.18*lift*v*v;
    Y-=.46*lift*pow(max(.0,v),6.);
    return vec3(X,Y,z);
}
void main(){
    float u=st.x,v=st.y,t=inkpot.x;
    vec3 p;
    vec3 n=vec3(0.,0.,1.);
    float id=.0,cut0=.0;
    if(slab==0 || slab==1){
        if(slab==1){
            id=floor(st.y*34.+.001);
            v=fract(st.y*34.+.001)*2.;
            float a=id/34.;
            cut0=v;
            v=.036+.89*a+.017*sin(a*21.+u*5.)+.02*a*sin(u*14.5+t*1.46+id*.38);
            v+=.0037*cut0*(.17+hash(id)*1.63);
        }
        vec2 q=vec2(u,v);
        p=face(q);
        vec2 d=vec2(.001,.0);
        vec3 a=face(q+d)-face(q-d);
        vec3 b=face(q+d.yx)-face(q-d.yx);
        n=normalize(cross(a,b));
        if(slab==1)p.z+=.017;
    }else if(slab==2||slab==3){
        // Finely divided sheets peel off the top as the pressure reaches each point.
        float N=slab==2?107.:427.;
        id=floor(st.y*N+.001);
        v=fract(st.y*N+.001)*2.;
        float r=hash(id+comb.x);
        float g=hash(id*.327+4.);
        float b=hash(id-39.247);
        float h=hash(id+8.3574);
        float root=fract(.618*id+1.236);
        float sep=(root-.5)*3.52;
        float crossWind=inkpot.w;
        float tick=fract(.029*f+r);
        float lift=bell((sep-.09)/1.12);
        float u0=.5+.125*(wind.x+sep);
        p=face(vec2(u0,.92+.074*h));
        float pressure=lift*wind.y;
        float spread=(.046+pressure*(.09+.43*b))*(1.+.28*sin(3.4*t+3.*root));
        float s=u;
        if(slab==3){
            s=(tick+u*.14);
            spread*=1.46*b+.74;
        }
        float angle=1.63+4.36*s*h+.42*g;
        float length0=(.36+.64*g)*s*spread;
        float w=(.009+.033*b*b)*sin(pi*u)*(1.+.31*pressure);
        if(slab==3)w*=.26;
        float width=(v-.5)*w;
        float off=spread*(.036+sin(s*(1.62+2.44*b))*.35);
        float x=-1.19*length0-.4*pressure*length0+.28*sin(angle)*off;
        float y=off*(.48+g*.74)+.17*s*length0+.057*sin(9.41*s+14.*b)*s;
        if(slab==3){
            float life=sin(tick*pi);
            y+=.15*g*life;
            width*=life;
            x+=.56*(r-.5);
        }
        p+=vec3(x-.38*crossWind*s,.97*y+width,.056+.24*g*s);
        p.x+=width*(.5+cos(angle));
        cut0=r;
    }else{
        // A second independent curl runs along the foot of the held plate.
        float x=(u-.5)*10.;
        float j=bell((x+.6-.26*sin(.88*t))/.82);
        float q=bell((x+1.6)/.76);
    float y=-3.05+(2.26+.071*sin(2.8*x+1.14*t)+.31*j+.22*q)*v;
        p=vec3(x-.42*j*v*v+.27*v*q,y,wind.w+.86+.07*sin(2.*x)+.19*v);
    }
    web=vec4(u,v,id,cut0);
    world=p;
    normal=n;
    p.yz=rot(comb.z)*p.yz;
    p.xz=rot(comb.y)*p.xz;
    p.xy=rot(map.z)*p.xy*map.w;
    p.xy+=map.xy;
    p.z+=comb.w;
    stamp=p;
    float d=1.-p.z*.25;
    gl_Position=vec4(p.x*.5625,p.y,d-.095,d);
}
