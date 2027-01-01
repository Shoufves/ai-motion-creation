#version 330
//ink
uniform vec4 reach;
in vec2 st;
out vec3 mat;
flat out vec3 index0;
void main(){
    float idx=floor(st.y*120.+.211);
    float v=2.*(st.y*120.-idx);
    float tier=floor(idx/10.);
    float strip=mod(idx,10.);
    float u=st.x;
    float x=2.*v-1.;
    float z0=17.23+11.23*tier;
    float phi=tier*1.819+.28*sin(tier*3.29)+reach.x;
    float q=strip<5.?1.:-1.;
    float j=mod(strip,5.);
    float angle=phi+q*(.31+2.22*u)+.24*(1.-u);
    float r=4.21+1.08*sin(1.46*tier);
    r+=.124+1.78*u*u;
    float z=z0-3.2+6.35*u-.54*cos(6.3*u);
    float w=.31*pow(max(.0,sin(u*3.1415)),.78);
    if(j<3.){
        r+=j*.294-.52;
        z+=.21*j;
        r+=x*(j<1.?.079:j<2.?.031:.057);
    }else if(j<4.){
        r+=.32*cos(24.*u)+x*.017;
    }else{
        z-=.22;
        r+=.75+x*w;
    }
    vec2 p=spin(reach.y*angle)*vec2(r,0.);
    float lean=.75*sin(phi);
    z+=.60*p.x+.36*p.y;
    p.y*=.73+.16*sin(phi*1.06);
    p=spin(aim.z+lean)*p;
    p+=vec2(1.17*cos(phi+.31),sin(phi+.64));
    float depth=z-clock.x-reach.z;
    vec2 clip=aim.xy*depth+1.48*p;
    gl_Position=vec4(clip/vec2(1.777778,1.),.998*depth-.1,depth);
    mat=vec3(u,v,depth);
    index0=vec3(j,tier,q);
}
