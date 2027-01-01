#version 330
//ink
uniform int layer;
uniform float count;
in vec2 st;
out vec2 pos;
flat out vec4 detail;
void main(){
    float row=st.y*count;
    float i=floor(row+.211);
    vec2 q=vec2(st.x*2.-1.,4.*(row-i)-1.);
    float v=i+float(layer)*530.;
    float a=noise1(v+.71),b=noise1(v+22.1),c=noise1(v-11.),d=noise1(v+58.);
    float theta=a*TAU;
    float z=clock.x,ph=fract(b-z*(layer==1?.037:.015));
    float R=(.034+.687*pow(c,1.32))/(.032+ph);
    float w=(.00034+.0031*d*d)/(ph+.065);
    if (layer==1) {R=R*1.53+.24; w*=1.34;}
    if (mode==1) R=.24+3.7*ph+.19*clock.w*.095;
    if (mode==2||mode==3) R+=.12;
    float long0=mode==1?1.:1.+R*(.088+.088*c)/max(.002,w)*(.03+.92*step(.7,d)+.27*b);
    if (layer==1 && mode!=1)long0*=2.46;
    if(d<.135){w*=4.1;long0=1.4;}
    vec2 center=vec2(R,0.);
    vec2 p=spin(theta+aim.z)*(center+w*vec2(q.x*long0,q.y));
    gl_Position=vec4((p+aim.xy)/vec2(1.777778,1.),.1,1.);
    detail=vec4(d,c,a,w);
    pos=q;
}
