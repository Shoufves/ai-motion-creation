#version 330
//ink
in vec2 st;
out vec3 uvw;
flat out vec4 dye;
uniform float count;
uniform int row;
void main(){
    float i=floor(st.y*count+.21);
    float v=2.*(st.y*count-i);
    float u=st.x;
    float seed=i+float(row)*83.61;
    float a=noise1(seed+22.), b=noise1(seed+7.), c=noise1(seed+.1), d=noise1(seed+40.4);
    float base=91.*i/count-1.;
    float depth=(row==0?32.:row==1?21.:31.)*(.56+.76*a);
    float z=base+(u-.53)*depth+v*(d-.5)*4.;
    float rot=i*2.39996+c*.96+z*.076+clock.y*.121;
    float angle=rot+(1.-u)*(.36-.83*a)+.26*sin(u*4.2+b*5.);
    float ribs=.5+.5*cos(angle*3.+.18);
    float w=(row==0?.037:row==1?.395:.605)*(.52+a)*(.24+.76*sin(u*2.91));
    float side=2.*v-1.;
    float r=(row==0?3.2:row==1?2.2:1.52)*(.91+b*1.37);
    r+=1.2*ribs+1.6*pow(abs(2.*u-1.),3.);
    r*=1.+.21*sin(z*.23+u*1.7);
    float pluck=clock.w;
    float response=(1.-smoothstep(.1,1.52,abs(mod(i+2.,5.)-mod(pluck,5.))));
    angle+=side*w*.41+.24*sin(pluck*1.29+d*3.1)*clock.z;
    r+=side*(.47-a)*w*2.54+aim.w*(1.8+.9*sin(u*6.2+pluck*1.92+c));
    r+=response*aim.w*(.92-2.17*sin(u*3.));
    float forward=z-clock.x;
    vec2 p=spin(aim.z+angle)*vec2(r,0.);
    p+=vec2(.51*sin(z*.109)-.15, .26*sin(z*.17)-.47);
    float lens=1.48;
    gl_Position=vec4((p*lens+aim.xy*forward)/vec2(1.777778,1.),forward*.998-.1,forward);
    uvw=vec3(u,v,forward);
    dye=vec4(a,b,c,d);
}
