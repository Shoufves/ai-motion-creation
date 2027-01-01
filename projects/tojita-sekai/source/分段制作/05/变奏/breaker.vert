#version 330
//sky05
in vec2 st;
uniform vec4 cam,jet;
uniform float side,num;
uniform int layer;
out vec3 grain;
out vec4 paper;
vec3 wave(float z,float v){
    vec2 t=vec2(z*.033+.37*side,v*.71);
    vec4 a=textureLod(paint,t,layer==0?3.2:5.9),b=textureLod(foil,t*1.83,layer==0?3.1:6.);
    float swell=sin(z*.37+side*1.62);
    float k=jet.y;
    float lip=ss(.07,.64,v);
    float radius=3.76+.56*sin(z*.293-side)+.48*swell+.42*a.g+.92*ss(.2,.0,v)+.39*max(0.,z-jet.x-10.);
    float theta=mix(-1.64,.99+.18*swell+.31*side*sin(.143*z)+.18*b.g,v);
    theta+=.82*k+.13*(a.b-.5);
    float edge=ss(.54,.96,v);
    radius+=.38*(b.g-.38)+1.15*edge-1.64*ss(.0,.22,v);
    vec2 p=vec2(side*cos(theta),sin(theta))*radius;
    p.x+=side*(.05+.42*edge*b.r-.52*lip*(1.-edge));
    p.x*=1.49-.41*k;
    p.y+=.22*swell+.31*(a.g-.4)-.021*(z-jet.x);
    p.y-=k*(.085*(z-jet.x)+1.);
    p.x+=side*ss(.09,.38,v)*.102*max(0.,z-jet.x-9.);
    p.x+=side*jet.w*(1.2+max(0.,z-jet.x)*.64);
    p.y-=jet.w*jet.w*(20.+2.68*max(0.,z-jet.x));
    grain=vec3(t,z);
    paper=vec4(v,edge,swell,a.b);
    return vec3(p,z-jet.x);
}
void main(){
    float i=floor(st.y*num+.001),v=fract(st.y*num+.001)*2.;
    float a=hash(i+side*134.),b=hash(i*1.8+side*41.),d=hash(i*3.71+12.1);
    float u=st.x;
    vec3 p;
    if(layer==0){
        float z=jet.x-2.+u*12.+65.*u*u*u;
        p=wave(z,st.y);
    }else if(layer==1){
        float z=jet.x-2.+u*12.+64.*u*u*u;
        float strip=.08+.9*a+.047*sin(z*.31+i);
        p=wave(z,strip+v*(.001+.011*b*b)*(.53+.48*sin(z*.52+i)));
        p.xy*=.949-.082*d;
        paper=vec4(u,v,b,a);
    }else{
        float z=a*196.-11.;
        p=wave(z+u*(.17+2.38*b),.13+.85*d);
        p.xy*=.48+.47*b;
        p.x+=side*(v-.5)*(.006+.094*pow(b,4.))*sin(PI*u);
        p.y+=.29*sin(u*2.1)*d;
        paper=vec4(u,v,d,a);
    }
    gl_Position=lens05(p,cam.xy,cam.z,cam.w);
}
