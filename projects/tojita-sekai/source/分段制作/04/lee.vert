#version 330
//common
layout(location=0) in vec2 st;
uniform vec4 impulse;
uniform int stratum;
out vec4 map;
out vec3 place;

void main(){
    float j=wake.w, v=st.y, a=impulse.x, b=impulse.y, c=impulse.z;
    float r=(st.x-.5)*2.;
    float x=r*(19.+78.*r*r);
    float p=x-wake.x;
    float t=.086*p+.12*j;
    float chop=sin(t*2.13+.81*j)+.52*sin(3.7*t+.4);
    float u=v;
    float ramp=.5+.5*cos(t+1.37*j+.41);
    float swell=.56+.44*ramp+.116*chop;
    float lift=impulse.w>1.5 ? .78+.26*a+.23*b-.32*c : .21+.49*a+.24*b+.09*c;
    float z,y;
    if(impulse.w<.5){
        // A submerged section shows through intact water before the banks turn up.
        x=18.*r;
        p=x-wake.x;
        z=v*19.;
        y=.065;
    }else{
        float start=6.3+.2*max(x,0.)+1.54*chop;
        float angle=lift*swell*(1.+.14*j);
        float shear=.72+.25*cos(.29*p+j+.15)+.086*sin(.51*p-.6*j);
        if(stratum==1)u=.79+.13*shear;
        float theta=u*angle*(.81+.24*shear);
        float radius=(17.+1.62*ramp)/max(.001,angle);
        z=start+radius*sin(theta);
        y=radius*(1.-cos(theta))-.23+.31*u*chop+.25*shear*u;
        float edge=textureLod(foil,vec2(p*.052,j*.29+u*1.2),2.).a;
        y+=u*(edge-.45)*.36;
        if(stratum==1){
            float h=(v-.11)*(4.6+7.2*shear+.69*chop)*(.62+.38*ramp);
            y+=h*cos(theta*.84);
            z-=h*sin(theta*.84);
            x+=j*.44*h;
        }
    }
    map=vec4(p,u,v,j);
    place=vec3(x,y,j*z);
    gl_Position=project(place);
}
