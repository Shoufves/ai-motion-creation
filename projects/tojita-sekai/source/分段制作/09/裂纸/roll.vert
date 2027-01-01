#version 330
in vec2 st;
uniform vec3 loc,bx,by,bz,last;
uniform vec4 hinge;
uniform vec3 load0;
uniform sampler2D Rip;
out vec2 uv;
out vec2 paintXY;
out vec3 world;
out float fadeaway;
out float rip;
out float turning;
const float PI=3.14159265;
void main(){
    uv=st;
    float u=st.x,v=st.y;
    float a=hinge.x+hinge.y*u;
    float k=load0.z;
    float theta=a/(2.*PI)+.5;
    vec4 sample0=textureLod(Rip,vec2(theta,.5),0.);
    vec2 axis=vec2(cos(a),sin(a));
    vec2 right=vec2(-axis.y,axis.x);
    float rag=sample0.x-sample0.z;
    // Seat the paper foot outside the cut. The free tip still follows the smooth profile.
    float r=mix(sample0.x,sample0.z,.27+.73*smoothstep(.0,.72,v))+.024*(1.-v)-.014*v;
    r+=.006*rag;
    float toe=pow(max(.0,1.-u*u),.67);
    float reach=hinge.z*toe*(.94+.103*sin(5.8*u+k)+.02*cos(17.*u+k));
    float l=reach*v;
    float theta0=load0.x+.51*u*hinge.w+.19*k*.014;
    float omega=.66+1.12*load0.x*.51+.26*cos(4.*u+k);
    float now=theta0+omega*(v-.45);
    float dx=-(sin(now)-sin(theta0-.45*omega))*reach/omega;
    float dz=-(cos(theta0-.45*omega)-cos(now))*reach/omega;
    float sway=load0.y;
    float press=sway*(.91+.18*sin(3.*u+k));
    vec2 ground=axis*r;
    paintXY=ground-l*axis;
    float along=hinge.w*l*(v+.12);
    vec2 coord=ground+axis*(dx+sway)+right*(along+.093*sway);
    if(k<.5){
        // The broad sky turns over a vertical crease, not rays from the centre of the tear.
        // Two adjacent, developable panels share one hinge and one continuous print.
        float y=-.158+.826*u;
        float x=-1.09+.28*u*u-.088*u;
        float envelope=pow(max(.0,1.-pow(abs(u),3.2)),.72);
        float span=(.891+.062*sin(6.*u+.63)+.044*sin(14.*u))*envelope;
        float creaseline=.685+.128*u;
        float first=min(v,creaseline);
        float second=max(.0,v-creaseline);
        float drive=theta0+.23*u;
        float edge=drive+1.17*smoothstep(.45,2.68,drive)-.16*u;
        float arc=.77;
        float hinge0=drive-arc*.44;
        float dx1=(sin(hinge0+first*arc)-sin(hinge0))/arc;
        float dz1=(cos(hinge0)-cos(hinge0+first*arc))/arc;
        float dx2=(sin(edge+second*1.47)-sin(edge))/1.47;
        float dz2=(cos(edge)-cos(edge+second*1.47))/1.47;
        float slip=span*v*(.14+.07*u);
        paintXY=vec2(x+v*span,y-slip);
        coord=vec2(x+span*(dx1+dx2)-sway,y-slip-.24*sway);
        dz=-span*(dz1+dz2);
        now=v>creaseline?edge+1.47*second:hinge0+first*arc;
    }
    coord.x+=-.129*coord.y;
    coord.y*=1.06;
    world=last+vec3(coord,dz-.026-press)*24.;
    vec3 pt=world-loc;
    float depth=dot(bz,pt);
    rip=rag;
    turning=now;
    fadeaway=depth;
    gl_Position=vec4(1.02375*dot(pt,bx),1.82*dot(pt,by),depth-.093,depth);
}
