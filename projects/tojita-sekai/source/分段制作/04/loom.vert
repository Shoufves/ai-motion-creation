#version 330
//common
layout(location=0)in vec2 st;
uniform vec4 block,wind; // foot x,z,rise,handedness; pitch,proportion,reflected,wake
out vec4 tag;
out vec3 world;
out vec3 local;
const float pi=3.14159265;
vec3 bezier(vec3 a,vec3 b,vec3 c,vec3 d,float t){
    float v=1.-t;
    return (a*v+3.*b*t)*v*v+(3.*c*v+d*t)*t*t;
}
vec3 spine(float u,float k,float reach){
    float type=sin(1.72*block.x);
    vec3 root=vec3(.0,-.047,.0);
    vec3 turn=vec3(-.028-.26*type,.44,-.15);
    vec3 head=vec3(.58,1.061+.22*type,.36);
    vec3 tip=vec3(.82,.89-.29*type,.41);
    if(k<.0){
        turn=vec3(.26,.151+.16*type,.064);
        head=vec3(.55,.48-.19*type,.2);
        tip=vec3(.82,.86,.41);
    }
    turn.z+=reach*(.08-.22*k);
    head.z+=reach*(.09-.12*k);
    if(k<0.)tip=vec3(.82,.89-.29*type,.41);
    return bezier(root,turn,head,tip,u);
}
vec3 cords(float u,float v,float i,float reach){
    float h=pow(i,.764);
    vec3 upper=spine(.05+.92*h,1.,reach);
    vec3 lower=spine(.24+.74*h,-1.,reach);
    float r=pow(max(0.,sin(pi*i)),.69);
    vec3 p=mix(upper,lower,u);
    p.z+=r*sin(pi*u)*(.14+.07*reach);
    float w=.00123+.00173*i;
    return p+w*(v-.5)*vec3(.92,.48,.52);
}
void main(){
    float u=st.x,v=st.y;
    float reach=wind.w;
    float a=0.;
    vec3 p;
    float index=0.;
    if(slab==0){
        // The asymmetric bow of a pressure vane.
        float rim=floor(v*12.+.0001);
        v=fract(v*12.+.0001)*2.;
        float key=mod(rim,2.);
        float side=key<.5?1.:-1.;
        float type=floor(rim*.5);
        float corner=sin(pi*u);
        float s=u;
        if(type==2.)s=u*.86+.029;
        p=spine(s,side,reach);
        vec3 tangent=normalize(spine(s+.001,side,reach)-spine(s-.001,side,reach));
        vec3 right=normalize(cross(vec3(0.,0.,1.),tangent));
        vec3 front=normalize(cross(tangent,right));
        float thick=side>0.?(.024+.056*pow(1.-u,2.)+.011*max(0.,corner)):(.013+.077*pow(1.-u,2.8));
        float thickness=thick;
        float border=.65;
        if(type==1.){p+=right*thick*side*.72;thickness*=.37;}
        if(type==2.){p-=right*thick*side*.87;thickness*=.37;}
        if(type==3.){p+=front*thick*.58*side;thickness*=.49;border=.33;}
        if(type==4.){p+=right*thick*side*1.22;thickness*=.143;}
        if(type==5.){p+=right*thick*side*1.46;thickness*=.04;}
        float theta=2.*pi*v+.41*s;
        float c=cos(theta),d=sin(theta);
        float g=sign(c)*pow(abs(c),border);
        float h=sign(d)*pow(abs(d),border);
        float tip=ramp(1.,.883,u);
        p+=thickness*(right*g+front*h*.64)*tip;
        a=c+.51*d;
        index=type;
    }else if(slab==1){
        float n=floor(v*40.+.0001);
        v=fract(v*40.+.0001)*2.;
        float j=n/39.;
        index=n;
        p=cords(u,v,j,reach);
        a=.7-.27*cos(j*8.);
    }else if(slab==2){
        float n=floor(v*5.+.0001);
        v=fract(v*5.+.0001)*2.;
        float j=(n+.03+v*.956)*.199;
        index=n;
        p=cords(u,.5,j,reach);
        float lift=ramp(.03,.23,j)*ramp(1.,.73,j);
        float blade=wind.x+.41*n;
        float pull=sin(pi*u)*v*(.19+.81*reach)*lift;
        p.z+=pull*.33;
        p.y+=pull*.13;
        p.x+=pull*.12;
        p.z+=.027*lift*sin(pi*u)*sin(blade+u*7.6+f*.23);
        a=j;
    }else if(slab==3){
        float z=2.*pi*v;
        float base=.136*(1.-.56*pow(u,.43));
        p=vec3(base*cos(z)+.015,.16*u-.052,base*sin(z)*.91);
        a=sin(z)+.11*cos(z*12.);
    }else{
        // A continuous sheet of ocean flung off the root. Each station answers after the tip.
        float n=floor(v*6.+.0001);
        v=fract(v*6.+.0001)*2.;
        float t=wind.w;
        float h=sin(pi*u);
        float b=.118*n;
        p=vec3(.037+b*u-.14*u,.013,.033);
        p.z+=t*(.25+.33*b)*u+.083*h+.03*cos(3.*u+n);
        p.x+=u*(.14+.24*t+.29*b);
        p.y+=pow(max(h,.0),1.+b+u*t)*t*(.28+.32*sin(1.8*n+block.x))*(.43+.59*v);
        p.y+=.032*(v-.16)*h;
        index=n;
        // The large lee harp sheds water only at the foot, below the passing camera.
        if(block.x==-80.)p*=.245;
    }
    local=p;
    vec3 end=vec3(block.x,.0,block.y);
    p.x*=wind.y;
    p.z*=block.w;
    p.xz=rot(wind.x)*p.xz;
    p*=block.z;
    p+=end;
    tag=vec4(u,v,a,index);
    world=p;
    p.y*=wind.z;
    gl_Position=project(p);
}
