#version 330
//sky05
uniform vec4 relay;
in vec2 st;
out vec2 src;
out float pressure;
void main(){
    float F=relay.x,i=relay.y,t=relay.z;
    vec2 p=(st*2.-1.)*vec2(1.7777778,1.);
    src=p;
    float a=(t+.86)/relay.w;
    float k=pow(a,1.18);
    float u=ss(0.,1.,a);
    float s=i==0.?-1.:1.;
    float z=1.;
    vec2 pt=p;
    // Each piece owns a hinge, a material distance and a different near plane.
    if(F==5825.){
        vec2 o=vec2(-.45,-.047);
        vec2 q=p-o;
        if(i==0.){
            // The printed seed and the raised paper share the calyx's optical axis.
            float swell=ss(5824.,5829.,f);
            float turn=ss(5825.,5833.,f);
            float A=1.-pow(1.-sat((f-5824.61)/10.39),2.03);
            float B=1.-pow(1.-sat((f-5824.31)/9.69),2.48);
            vec2 center=o+vec2(.6*A+.86*B-.35*t/35.,.21*A+.39*B-.27*t/35.);
            z=1./(1.+1.92*swell);
            center-=vec2(.64,.91)*swell+vec2(3.87,1.21)*turn;
            pt=center*z+q-rot(.8)*vec2(.427*turn,0.);
        }else{
            float side=i==1.?1.:-1.;
            z=1.-a*(1.22+side*.146*q.x)-.24*abs(q.y)*k;
            pt=o*z+rot(.24*side*u)*q+vec2(.57*side,.58*side)*k;
        }
    }else if(F==5895.){
        vec2 o=vec2(-.19,.12);
        vec2 q=p-o;
        if(i==2.){
            vec2 tip=vec2(.92,.615);
            float kick=pow((t+.21)/3.08,1.26);
            z=1.-1.26*kick;
            pt=(p-tip)+tip*z-vec2(1.55,.96)*kick;
        }else{
            float h=dot(q,vec2(.34,1.));
            z=1.-a*(1.09+.34*abs(h)+.09*s);
            pt=o*z+rot(-.28*k)*q+vec2(-.68*s,1.02*s)*k;
        }
    }else if(F==5966.){
        vec2 o=vec2(-.12,-.16);
        vec2 q=p-o;
        float phi=(.91+.16*s)*k;
        float x=q.x-.19*sin(4.*q.y);
        z=1.-.81*a-abs(x)*sin(phi)*.73;
        pt=o*z+vec2(x*cos(phi)+.19*sin(4.*q.y),q.y);
        pt+=vec2(1.45*s,-.47)*k+vec2(.245*s,0.)*u;
    }else if(F==6387.){
        vec2 o=vec2(.47,.195);
        vec2 q=p-o;
        vec2 q0=rot(-.39)*q;
        if(i==2.){
            z=1.-1.06*a;
            pt=o*z+q+vec2(-1.28,-.94)*k;
        }else{
            float phi=k*(1.29+.25*s);
            z=1.-.81*a-.84*abs(q0.y)*sin(phi)+.14*q0.x*u;
            q0.y=q0.y*cos(phi)+s*1.31*k;
            pt=o*z+rot(.39-.23*u)*q0+vec2(-1.32,-.16)*k;
        }
    }else if(F==6457.){
        vec2 o=vec2(.253,-.181);
        vec2 q=p-o;
        vec2 tang=rot(.56+i*PI*.5)*vec2(1.,0.);
        float along=dot(q,tang);
        float fold=(.89+.17*sin(i*4.))*u;
        z=1.-a*(.88+.13*cos(i))-.79*abs(along)*sin(fold);
        vec2 d=q+(cos(fold)-1.)*along*tang;
        pt=o*z+rot(.19*u)*d+tang*(.194*a+1.43*k);
    }else if(F==6527.){
        vec2 o=vec2(-.07,-.44);
        vec2 q=p-o;
        if(i==2.){
            z=1.-1.71*a;
            pt=o*z+q+vec2(-.28,-.67)*k;
        }else{
            float bend=.41*k*s+q.y*.27*u;
            z=1.-a*(.69-.18*s)-sin(.98*k)*abs(q.x)*.69;
            pt=o*z+rot(-bend)*q+vec2(1.18*s+.43,-.48)*k;
        }
    }else if(F==6668.){
        vec2 q=p-vec2(.21,.05);
        if(i==2.){
            z=1.-1.26*k;
            pt=rot(-.66*k)*p+vec2(-.71,-1.36)*k;
        }else{
            float phi=.82*k;
            z=1.-a*.91-abs(q.y)*sin(phi)*.77;
            pt=vec2(.21,.05)*z+rot(-.29*u)*q+vec2(-.37*s,1.33*s)*k;
        }
    }else{
        vec2 o=vec2(.16,.17);
        vec2 q=p-o;
        float phi=1.21*k;
        z=1.-a*.72-.51*abs(q.y)*sin(phi);
        pt=o*z+rot(.13*u)*q+vec2(-.74*s,1.19*s)*k*k;
    }
    pressure=a;
    float depth=(F==5895.&&i==2.)?-.36*z:z-.017;
    gl_Position=vec4(pt.x*.5625,pt.y,depth,z);
}
