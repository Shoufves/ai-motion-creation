#version 330
//common
layout(location=0)in vec2 st;
out vec4 wave;
out vec3 mark;
uniform vec4 sweep,stretch,kick;
float h(float n){return fract(sin(n*137.5+3.94)*718.592);}
void main(){
    float u=st.x;
    float k=slab==1?56.:slab==2?154.:1.;
    float g=floor(st.y*k+.001);
    float v=slab==0?st.y:fract(st.y*k+.001)*2.;
    float seed=g+kick.z*3.;
    float a=h(seed);
    float b=h(seed+14.85);
    float c=h(seed+9.);
    float tr=stretch.w;
    float crest=stretch.y;
    float side=kick.x;
    float d=3.14159265*u;
    float row=slab==0?0.:g/k;
    float cut0=slab==0?.0:.07+.44*row+.12*b;
    float delta=slab==0?1.:slab==1?.44+.34*a:.021+.087*b;
    float s=cut0+delta*u;
    float idx=slab==0?v:1.;
    float w=pow(max(.0,sin(3.14159265*s)),.57);
    float chop=smoothstep(.14,.82,s);
    float t=(f-5140.)*.08;
    float angle=stretch.x;
    vec2 uv=vec2(.29*s-.079*t+.19*side,.107*idx+.4*row);
    float chip=textureLod(foil,uv,2.7).b;
    float r=sin(12.*s-2.1*t)*.016+.033*chip;
    float lip=(.73+.636*side+tr*.35)*crest;
    float flow=lip*w*(.76+1.28*s)*(1.-.4*pow(1.-idx,.66));
    float x=4.33*s-(.132+1.74*crest)*w*idx*(.69+.25*side)*chop;
    float y=s*(.24+.37*side)+flow*idx+w*(.068*idx+.04+chip*.011);
    y+=s*s*s*crest*1.34*side;
    float z=0.;
    if(slab>0){
        float sh=pow(max(0.,sin(d)),.57);
        float peel=slab==1?1.:1.63;
        float dep=tr*row;
        float yaw=(.09+.72*row)*(.76+.28*b);
        float E=(.06+crest*.73)*(1.21*a-.11)*peel;
        float arm=(.31+.69*b)*(1.+.46*dep);
        x+=yaw*sh*arm+.38*dep+.04*side;
        y+=w*E*(.27+.67*u)+.28*dep;
        z=(a-.22)+dep*b*.76;
        float tapered=(v-.5)*sh;
        y+=tapered*(slab==1?.017+.11*c*c*c:.007+.031*a);
        x+=tapered*(slab==1?.035:.068);
        y+=r;
        if(slab==2){
            float p=fract(a*3.+.045*t);
            y+=p*row*.38;
            x+=.148*t+.17*p;
        }
    }
    if(slab==0)y+=w*r*idx;
    vec3 p=vec3(x,y*side,z);
    mark=p;
    p.yz=rot(angle)*p.yz;
    p.xy=rot(sweep.z)*p.xy*sweep.w+sweep.xy;
    wave=vec4(s,v,a,row);
    float depth=1.-(p.z+kick.w)*.25;
    gl_Position=vec4(p.x*.5625,p.y,depth-.021,depth);
}
