#version 330
//sky05
in vec2 st;
uniform vec4 cam,ride,wave;
uniform int layer,page;
uniform float num;
out vec3 sampleAt;
flat out vec4 notes;
out vec3 world;
void main(){
    float i=floor(st.y*num+.0001),u=st.x,v=fract(st.y*num+.0001)*2.;
    float a=hash(i*2.16+float(layer)*27.2);
    float b=hash(i*.64+1.),c=hash(i*6.48+float(layer)*3.16);
    float side=mod(i,2.)*2.-1.;
    float angle=TAU*u+.26*i;
    vec2 footprint=vec2(cos(angle),sin(angle));
    float sh=layer==1?.16+.31*b:layer==0?.58+1.08*c:1.26+2.36*b;
    float high=layer==2?11.+8.4*c:layer==1?6.1+7.6*b:6.9+7.8*b;
    float peak=ss(.74,1.,v);
    float tip=.35+.38*c+.23*a;
    float section=(1.-(.84-.31*b)*ss(.83,1.,v))*(1.-ss(.9166,1.,v));
    float spine=footprint.x*.47+footprint.y*.7;
    vec3 rod=vec3(footprint.x*sh*section,(v-.34*(1.-v))*high+spine*sh*peak*section*.91,footprint.y*sh*section);
    rod.x+=sh*(1.27*a-.64)*v;
    if(page>=2){
        rod.y-=high*(1.-v)*1.61;
        rod.x+=v*v*sh*(a-.59);
    }
    float z=3.2+112.*(i+.3*b)/num;
    vec3 p;
    float depth0;
    if(page<2){
        float zone=.39*sin(.074*z)+.71+.21*a;
        float bay=sin(z*.132+side*1.42);
        float mid=2.5+6.5*a;
        float d=side*(high+mid-rod.y+1.83*bay);
        vec2 pt=rot(zone)*vec2(rod.x+(c-.5)*16.8,d);
        p=vec3(pt,z+rod.z);
        p.xy+=vec2(-1.76*sin(.054*z),.68*cos(.079*z));
        float travel=(layer==1?8.6:layer==2?11.3:0.)*sin(3.14159265*ride.y);
        depth0=p.z-ride.x-travel;
        p.xy+=vec2(1.3*sin(ride.x*.073),-.63*cos(ride.x*.07));
        p.z=depth0;
    }else{
        float row=floor(a*6.);
        float x=(i+b)/num*91.-32.-ride.x;
        float z0=4.83+row*2.71+1.9*b;
        if(row<1.&&layer!=2){
            float seat=ss(.88,.58,ride.y)*ss(.0,.21,ride.y);
            z0-=1.54*seat;
            x-=3.13*seat;
        }
        if(layer==2)z0+=4.;
        float y=.63*(rod.y-7.8)-.012*x*x-3.42+1.33*sin((x+ride.x)*.49)+.24*row;
        vec3 tangent=vec3(x+rod.x*.81,y,z0+rod.z*.68);
        // The camera banks over the ridge. The same long faces become
        // foreshortened cuts, seen from above, not a zoomed duplicate.
        float theta=-1.39*wave.z;
        vec2 ortho=rot(theta)*vec2(tangent.y,tangent.z-11.);
        p=vec3(tangent.x,ortho.x,ortho.y+11.-5.*ride.w);
        if(page==3)p.xy*=1.+.6*ride.w;
    }
    sampleAt=vec3(u,v,p.z);
    notes=vec4(a,b,c,side);
    world=p;
    gl_Position=lens05(p,cam.xy,cam.z,cam.w);
}
