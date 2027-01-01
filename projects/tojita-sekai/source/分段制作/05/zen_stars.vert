#version 330
//ink
in vec2 st;
out vec2 texel;
flat out vec4 code;
out float distance0;
uniform vec4 fold,rim;
uniform int group;
uniform float count;

void main(){
    float i=floor(st.y*count+.211);
    vec2 v=vec2(st.x,2.*(st.y*count-i));
    float id=i+153.*float(group);
    float a=noise1(id+.3), b=noise1(id+122.5), c=noise1(id+78.2), e=noise1(id+.01);
    float face=mod(i,2.);
    vec2 local=v*2.-1.;
    float z=group==0?152.*v.x:148.*c;
    float offset=(a-.5)*(b-.5)*4.;
    float t=.092*z+.82*sin(.063*z+.5);
    float sharp=pow(wave(1.9*t+.5),4.);
    float fan=smoothstep(45.,82.,z);
    float tip=fold.w;
    float turn=face*3.14159265+t*(.83-.16*fan)+.79*sin(1.3*t)+.03*clock.w;
    float rad=3.61+2.54*wave(1.12*t)+.58*sin(2.1*t)+.45*face;
    rad+=fan*(1.42+1.4*sin(.39*t));
    float spread=(2.64+.82*sin(5.*t)+1.36*sharp)*(1.+tip*.21);
    float cols=group==0?(.013+.04*e*e):0.;
    rad+=spread*(offset+local.y*cols);
    turn+=.121*offset+.14*sin(t*2.1+.41*offset);
    rad=2.2+sqrt((rad-2.2)*(rad-2.2)+.54);
    float strat=(b-.5)*(.16+abs(offset)*.32);
    turn+=group==0?0.:strat;
    rad+=.36*sin(.4*z+2.*offset+face);
    vec2 point=spin(turn)*vec2(rad,0.);
    point.y*=.74+.26*fan;
    point+=vec2(1.07*sin(.056*z),.45+.44*cos(.13*z));
    if(group==3){
        point+=spin(e*TAU)*vec2(1.37*a,0.);
        point*=.79;
    }
    float w=group==1?.021+.055*a*a:group==2?.138+.65*pow(e,4.):.044+.108*e;
    w*=1.+.33*sharp;
    if(group==0)w=0.;
    float view=z-clock.x;
    float skew=group==3?1.+6.1*a:1.+.55*e;
    float len=max(.001,length(point));
    point*=1.+.94*exp(-len*.92);
    w=min(w,len*.35/skew);
    if (group>0)w*=min(1.,.2+abs(view)*.26);
    float theta=group==3?atan(point.y,point.x):.18*sin(t+.04*clock.x)+.48*offset;
    point+=w*spin(theta)*(local*vec2(skew,1.));
    float focus=1.37;
    vec2 proj=aim.xy*view+focus*spin(aim.z)*point;
    gl_Position=vec4(proj/vec2(1.777778,1.),.999*view-.12,view);
    code=vec4(face,b,e,a);
    texel=local;
    distance0=view;
}
