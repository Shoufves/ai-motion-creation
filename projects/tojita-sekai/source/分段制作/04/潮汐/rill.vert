#version 330
//ink
in vec2 st;
uniform float hand, count;
uniform int ply;
out vec4 v;
out vec3 face;
out float radius0;
void main() {
    float i=floor(st.y*count+.0001);
    float u=st.x, h=2.*fract(st.y*count+.0001);
    float id=i+hand*48.+61.*float(ply);
    float x=rnd(id),y=rnd(id*1.131),z=rnd(id*3.816+13.4);
    float t=crown.z;
    float lift=sp(5329.,5355.,f);
    float limit=(hand<0.?crown.x:crown.y)*PI;
    float seal=crown.w;
    float tilt=.35*(1.-lift)*sin(.43*i);
    float far=sp(5445.,5462.,f);
    float counter=sp(5394.,5403.,f);
    float alpha=0.,r=1.,depth=0.;
    float weight=0.;
    if(ply==0){
        // A curled slip of sea and its engraved underside. The narrow end trails the lip.
        float u0=u*(1.12+.94*x);
        alpha=limit-.27+.39*y-u0+.08*sin(1.78*t+i)+.48*seal+.16*optic.x;
        float turn=.23*sin(u0*2.31+1.14*t+.9*i);
        r=aperture.z+.26+.13*i+.17*sin(.84*i+.45*t)+turn+.39*u*u;
        r+=.33*far+(.21+.11*i)*counter;
        weight=pow(max(.0001,sin(PI*u)),.76)*(.064+.19*x);
        float pitch=1.38*cos(4.*u-.58*t+.81*i);
        r+=weight*(h-.5)*cos(pitch)+.049*sin(h*PI+u*6.21+.84*t);
        depth=weight*(h-.5)*sin(pitch)+.042*sin(5.*u+t+i);
        v=vec4(u,h,i,pitch);
    }else if(ply==1){
        // Parallax between crest foam and still horizon. Slivers leave in depth, not in rotation.
        float flow=fract(x+t*(.228+.15*y)+.047*optic.x+.08*optic.y);
        float span=.031+.51*pow(y,3.);
        float a=.02+.93*z;
        alpha=limit*a+.09*sin(1.22*t+id)+tilt+seal*(.14+.45*y);
        alpha+=u*span*(.24+.51*x)+.39*far;
        r=aperture.z+.36*y+.042+.33*flow+.018*sin(8.*u+i);
        r+=u*span*(.74+.31*x);
        weight=(.002+.035*pow(rnd(i*.73+hand*114.),4.))*sin(PI*u);
        alpha+=weight*(h-.5);
        depth=.57*flow*flow+.07*sin(y*6.)-.061;
        v=vec4(u,h,i,flow);
    }else{
        // Each sweep has its own perspective depth. The vanishing point does not roll.
        float j=i;
        float from=(i<3.?5373.:i<6.?5394.:5416.)+mod(i,3.)*4.+hand*.74;
        float pass=sp(from,from+17.+4.*y,f);
        alpha=PI*(.019+.134*j)+.46*pass-u*(.33+x*.21);
        float chirp=sin(3.2*u+pass*2.5+i);
        weight=(.38+.33*z)*pow(max(.0,sin(PI*u)),.72)*sin(pass*PI);
        r=aperture.z+.052+.07*pass+.89*u*u+weight*(h-.33)+.066*chirp;
        depth=.65*pass*pass+.22*u;
        v=vec4(u,h,i,pass);
    }
    vec2 p=vec2(hand*sin(alpha),-cos(alpha))*r;
    if(ply==0) p.y-=.52*(1.-lift);
    if(ply==1) p.y-=.38*(1.-lift);
    p.y+=.055*hand*sin(1.38*alpha+.63*t+id)*lift;
    float w=max(.013,1.-depth);
    face=vec3(x,y,z);
    radius0=length(p)/w;
    gl_Position=vec4((p+aperture.xy*w)/vec2(W,1.),.02,w);
}
