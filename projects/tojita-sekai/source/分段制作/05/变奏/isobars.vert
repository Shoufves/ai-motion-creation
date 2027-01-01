#version 330
//sky05
uniform vec4 ride,cam;
uniform float num;
uniform int layer;
in vec2 st;
out vec4 paper;
flat out vec4 key;
void main(){
    float id=floor(st.y*num+.0002);
    float i=layer==0?id:layer==1?mod(id,13.):4.+mod(id,9.);
    float u=st.x,v=fract(st.y*num+.0002)*2.;
    float a=hash(i*11.2),b=hash(i+.49),c=hash(2.13*id+97.);
    float gap=1.8+5.71*i+1.97*b+.142*i*i;
    float z=gap-ride.x;
    float side=mod(i,5.)<1.5?1.:-1.;
    float handed=mod(i,3.)<.7?-1.:1.;
    float angle=.17-.47*sin(i*.98)+.71*ss(3.,8.,i)+.18*a;
    float span=31.+a*21.;
    float x=(u-.5)*(span+1.8*max(0.,z));
    float y=v*v*(2.2+.071*max(z,0.));
    float seed=hash(id*.143);
    vec2 uv=vec2(u,v);
    if(layer==1){
        float length=.04+seed*.28;
        x=(a-.44)*7.+(c-.5)*15.+(u-.5)*span*length;
        y= .097-.13*hash(2.1*id)+.006*v*sin(PI*u)*seed;
        y+=.044*sq(2.*u-1.);
        z-=.4+1.68*seed;
    }
    if(layer==2){
        x=handed*(2.1+seed*5.5)+(.5-u)*10.;
        y=(v-.82)*.46;
        z-=.43;
    }
    float crest=4.9+.19*abs(x)+.48*sin(.37*x+b*16.)+.21*sin(.9*x+4.*i)+.42*a;
    float h=side*(crest+9.*y);
    if(layer==2)h=side*(5.98+11.8*y+.54*x*handed);
    float d=1.7+2.55*b;
    z+=.12*x*handed+.84*y+.065*abs(x);
    vec2 pos=rot(angle)*vec2(x,h);
    float lift=ss(37.,4.,z);
    pos+=rot(angle)*vec2(0.,side*(1.-ride.y)*(48.+max(0.,z)*2.6));
    pos.y+=.81*sin(i*2.41)-.07*(ride.x-gap);
    if(layer==2)pos.x+=handed*1.34;
    float open=ss(i-2.,i+.4,ride.z+1.);
    pos.x+=handed*(1.-open)*1.55;
    gl_Position=lens05(vec3(pos,z),cam.xy,cam.z,cam.w);
    key=vec4(i,a,b,side);
    if(layer==0)uv=vec2(x*.024+.5,y);
    paper=vec4(uv,z,seed);
}
