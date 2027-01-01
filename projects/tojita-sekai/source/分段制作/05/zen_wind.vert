#version 330
//ink
in vec2 st;
uniform vec4 beat;
out vec2 local;
flat out vec4 edge;
void main(){
    float k=floor(43.*st.y+.2);
    float x=st.x,y=2.*(st.y*43.-k);
    float seed=k+91.*beat.x;
    float a=noise1(seed+.78), b=noise1(seed+2.16),c=noise1(seed+1.1);
    float side=mod(beat.x,2.)>.5?-1.:1.;
    float lift=smoothstep(.0,.21,beat.y);
    float time=beat.y;
    float rr=.164+.21*time+2.88*time*time*time;
    float rake=beat.x==0.?-.79:beat.x==1.?1.82:beat.x==2.?-.21:beat.x==3.?2.31:beat.x==4.?.76:2.6;
    float angle=rake+side*((x-.5)*2.66+.49*(.5-a)+.52*time);
    float u=sin(x*3.14159265);
    float body=.042+.73*pow(b,4.);
    float width=body*pow(max(.001,u),1.5)*(.35+.65*lift);
    float d=1.1+5.*pow(x-.35,2.)+.8*a+.459*cos(x*3.58+a*.38+time);
    d+=1.25*pow(1.-c,3.)+width*(y-.5);
    float speed=.95+.5*b;
    vec2 p=spin(angle)*vec2(rr*d*speed,0.);
    p.y*=.84;
    p.x+=.34*side*rr;
    p=spin(aim.z)*p;
    vec2 q=p+aim.xy;
    gl_Position=vec4(q/vec2(1.777778,1.),.4,1.);
    local=vec2(x,y);
    edge=vec4(a,b,c,k);
}
