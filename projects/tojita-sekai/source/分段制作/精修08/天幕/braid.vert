#version 330
//ink
in vec2 st;
out vec3 material;
flat out vec3 palette;
uniform vec4 fold,rim;
void main() {
    float i=floor(st.y*16.+.211);
    float v=2.*(st.y*16.-i);
    float u=st.x;
    float side=mod(i,2.);
    float order=floor(i*.5);
    float angle=3.14159265*side;
    float z=146.*u;
    float d=z-clock.x;
    float t=.092*z+.82*sin(.063*z+.5);
    float sweep=t*(.83-.16*smoothstep(45.,82.,z))+.79*sin(1.3*t)+.14*sin(2.1*t);
    float span=3.77+2.54*wave(1.12*t)+.58*sin(2.1*t)+.45*side;
    float r=span;
    float q=.093+.034*cos(.69*t);
    float zBias=0.;
    if(order < 1.5){
        angle+=sweep+.03*clock.w;
        q=order<.5?.157+.062*wave(t*1.36):.021+.03*wave(1.95*t);
        angle+=order*(.244+.12*wave(t*1.57+.18));
        r+=order*(1.04+.76*wave(.71*t));
    } else {
        float turn=order-2.;
        float stagger=.79*(side-.5);
        float sweep2=.042*z+.45*sin(.104*z+.72*order)+1.49+turn*.93+.11*side;
        angle+=sweep2+.34*cos(1.41*order+.6*side)+.025*clock.w;
        r=4.37+1.08*cos(.18*z+2.71*order)+.671*turn+stagger;
        if(order==2.)q=.135+.061*wave(t*1.83);
        else if(order==3.)q=.049+.049*wave(t*.93+.13);
        else if(order==4.)q=.105+.041*wave(.95*t);
        else if(order==5.)q=.034+.006*wave(1.34*t);
        else q=.013+.009*wave(1.11*t);
        float lift=mode==6?1.:0.;
        angle+=lift*(-.71+.42*sin(order+.056*z));
        zBias=turn*.81+side*.57;
    }
    float gate=smoothstep(.06,.24,r*1.3/max(.01,d));
    q*=.37+.63*gate;
    angle+=q*(2.*v-1.);
    r*=1.+.099*(2.*v-1.)*sin(.79*t+side);
    vec2 point=spin(angle)*vec2(r,0.);
    point.y*=.79+.21*smoothstep(31.,68.,z);
    point+=vec2(.77*sin(.056*z+.08*order),.34+.36*cos(.13*z+.11*order));
    float depth=d+zBias;
    vec2 lens=aim.xy*depth+1.41*spin(aim.z)*point;
    gl_Position=vec4(lens/vec2(1.777778,1.),.999*depth-.108,depth);
    material=vec3(z,v,depth);
    palette=vec3(order,side,i);
}
