#version 330
//common
layout(location=0)in vec2 st;
out vec4 layer,form;
out vec3 W;
out vec2 panel;
float hash(float n){return fract(sin(n*.7534+.18)*1500.36);}
float sinc(float a){return a<.001?1.:sin(a)/a;}
float rushOff(float z){
    float r=rise(5394.77,5402.,f);
    float q=rise(5401.55,5412.,f);
    float pull=rise(1.,18.,z);
    return 2.05*sin(.24*z+.85)-2.41*rise(-3.,7.,z)-r*pull*(5.2+3.4*pull)-q*max(0.,z-14.)*.29;
}
vec3 bend(float s,float z,float offset,out vec4 stats){
    float handed=bank;
    float pulse=bank<0.?action.x:action.y;
    float aft=action.z-z;
    float peak=z+1.09*bank-.85*sin(f*.081+bank);
    float leeway=rise(-.5,5.4,aft);
    float bend=pulse*leeway*exp(-peak*peak*(peak>0.?.0073:.0151));
    bend+=leeway*.106*exp(-.012*(peak-10.)*(peak-10.));
    float strain=.79+.21*rise(-.8,7.3,aft);
    float k=(1.+.057*bank)*pi*bend;
    float a=s*k;
    float edge=rise(.08,.8,s);
    float tongue=rise(.86,1.,s);
    float sea=s*29.;
    float d=.34*action.w-.32*z;
    vec4 wave=textureLod(foil,vec2(.137*z+.017*d,.95*s+.31*bank),3.3);
    float fleck=wave.a-.47+.51*(wave.r-.43);
    float surf=(.034+.34*edge*bend)*fleck;
    float flute=s*.62*bend*sin(.65*z+.84*s-.21*action.w+bank);
    float center=(.67+.37*bank)*rise(.02,7.,aft)*rise(.0,.17,s);
    float breakup=.14*sin(1.63*z-.82*bank)+.13*sin(2.51*z+.24*f)+.18*sin(.51*z+bank);
    float gap=rise(.0,2.46,aft)*(.017+.155*max(.0,aft)+.36*sqrt(max(.0,aft)))*(.89+breakup);
    float path=rushOff(z);
    float within=rise(0.,.227,s);
    float mouth=(.5+.56*bend)*sin(3.14159*rise(.0,.17,s));
    float x=sea*sinc(a)+center+gap*(1.-within)+.56*mouth;
    float y=sea*(a<.001?.5*a:(1.-cos(a))/a)*(.72+.044*bank);
    y+=leeway*(mouth*(1.3+1.55*breakup)-.92*gap*(1.-rise(.0,.078,s)));
    y+=.52*leeway*rise(.2,1.,bend)*sin(.7*z+2.1*s);
    float drag=bend*s*(1.23+1.47*bank);
    float tilt=sin(.85*z+.41*bank-1.31*s);
    float l=(offset+surf+.22*flute+(.22+.13*bank)*bend*tongue*tilt);
    x-=sin(a)*l;
    y+=cos(a)*l+.16*flute;
    x+=bank*drag*.41+(1.-cos(a))*.48*tilt+.12*sin(.63*z+8.*s)*leeway*edge;
    z+=.74*flute+.51*drag+1.31*edge*bend*sin(1.56*s+.4*z+.34*bank);
    stats=vec4(a,bend,aft,gap);
    return vec3(bank*x+path*(1.-.82*rise(.02,.44,s)),y,z);
}
void main(){
    float u=st.x,v=st.y;
    panel=(st-.5)*vec2(3.55555556,2.);
    layer=vec4(st,0.,bank); form=vec4(0.);W=vec3(0.);
    if(slab==0){gl_Position=vec4(st*2.-1.,.999999,1.);return;}
    float t=action.w;
    float z=(v-.368)*69.;
    z+=pow(max(0.,(v-.68)/.32),3.)*107.;
    float s=u;
    float height=0.;
    if(slab==1){
        s=.19*u+.81*u*u;
        layer=vec4(s,z,v,bank);
    }else if(slab==2){
        z=(v-.5)*34.;
        s=.88+.12*u;
        height=(.035+.24*sin(pi*u))*(1.+.41*sin(z*1.8-t));
        layer=vec4(s,z,u,bank);
    }else if(slab==3){
        float i=floor(v*20.+.0001);
        float a=fract(v*20.+.0001)*2.;
        float r=hash(i-4.2*bank);
        float b=hash(12.4*i+bank);
        float h=.42+.58*b;
        s=.24+.78*u;
        z=-12.+23.*r+3.74*(h-.5)*u+2.*sin(4.*u+3.*i+.21*t);
        z+=(a-.5)*(.057+.41*b*b)*sin(pi*u);
        height=(.06+.45*b*b)*sin(pi*u)*(.71+.32*sin(i+7.*u+.34*t));
        layer=vec4(u,a,i,bank);
    }else if(slab==4){
        float i=floor(v*165.+.001);
        float j=fract(v*165.+.001)*2.;
        float r=hash(i+14.*bank);
        float n=hash(i*1.33-5.*bank);
        float dist=fract(t*.052+i*.31626+bank*.35);
        float w=sin(pi*dist);
        s=.846+.14*r+.114*dist+.19*u*dist*dist;
        z=-10.+20.*n+1.53*u*dist+.22*sin(i+2.*dist);
        height=(1.8*r+.8)*w*(1.-.76*rise(5385.,5393.,f))+(.5-j)*w*sin(pi*u)*.18;
        layer=vec4(u,j,i,bank);
    }else if(slab==5){
        z=action.z-96.*u;
        float rip=sin(.751*z+bank*1.35+.081*t)*.35+.31*sin(.93*z-.156*t);
        float amp=rise(.0,.061,u);
        s=.015+(.034+.127*v)*amp;
        z+=.33*sin(8.*v+.57*t)+v*v*1.95;
        height=amp*(.15+.34*sin(pi*v)+.29*rip);
        layer=vec4(u,v,z,bank);
    }else if(slab==6||slab==8){
        float i=slab==8?1.:0.;
        z=bank*.63+1.7*i+(.5-v)*.63+.49*sin(pi*u);
        s=.246+.761*u;
        height=(v-.13)*(5.46+2.36*sin(u*6.81+bank*3.+i));
        layer=vec4(u,v,z,bank);
    }else if(slab==7||slab==9){
        float loft=rise(5361.,5371.,f);
        float jump=rise(5380.,5392.,f);
        float throw0=rise(5394.55,5402.8,f);
        float gone=rise(5401.,5405.,f);
        float lead=rise(5394.5,5397.3,f);
        float path=rushOff(action.z)+1.39*jump+8.03*rise(5383.,5394.,f)+2.4*sin(1.39*pi*throw0)-4.*throw0-27.*gone;
        float high=1.28+.26*sin(t*.27)+1.79*loft+2.51*jump+.23*lead-1.96*throw0;
        float d=.5-.5*cos(u*pi);
        float w=pow(max(.0,sin(pi*pow(d,.584))),.78)*(1.17-.53*d);
        float a=2.*pi*v;
        vec3 p=vec3(.141*cos(a)*w-.048*w*sin(a),.098*(1.-d)+(.133*sin(a)-.135)*w,.5-d+.076*w*sin(a));
        if(slab==9){
            float trail=rise(5394.5,5398.,f);
            float width=(.42+1.52*trail)*(.024+u*.052+.014*sin(u*12.+t))*(1.-rise(.6,1.,u));
            p=vec3(0.,-.02-.097*u-.24*u*u+(v-.5)*width,-.394-u*(.18+1.81*trail+4.9*gone));
        }
        p.xy=R(31.+17.*sin(t*.42))*p.xy;
        p.yz=R(5.-12.*jump+5.*throw0)*p.yz;
        p.xz=R(64.+11.*cos(.3*t)+13.*throw0)*p.xz;
        W=vec3(path,high,action.z)+(4.51+1.57*loft+1.26*lead)*p;
        layer=slab==7?vec4(d,sin(a),cos(a),1.):vec4(u,v,0.,1.);
        gl_Position=proj(W);
        return;
    }
    W=bend(s,z,height,form);
    gl_Position=proj(W);
}
