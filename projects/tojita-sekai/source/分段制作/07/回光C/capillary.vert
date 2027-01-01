#version 330
uniform float t;
out vec3 ribbonUV;
flat out float group;
float s(float a,float b){return smoothstep(a,b,t);}
float h(float x){return fract(sin(x*182.1)*1425.112);}
vec2 cubic(vec2 a,vec2 b,vec2 c,vec2 d,float u){
    float v=1.-u;
    return v*v*(a*v+3.*u*b)+u*u*(3.*v*c+d*u);
}
// The painted scalp is pitched by profile.vert. Anchor each lock on its
// projected crown, then let its base fall while the free end is still aloft.
vec2 crown(float x,float y) {
    float d=clamp((t-8227.)/37.,0.,1.7);
    float release=s(8229.,8259.);
    float theta=.126*s(8218.,8235.)+.86*release;
    float z=409.*sqrt(max(.057,1.-.79*pow(abs(x)/527.,2.)-.88*pow(abs(y)/650.,2.)))+23.;
    float cy=y*cos(theta)+z*sin(theta);
    float cz=z*cos(theta)-y*sin(theta);
    float lens=(1.+release*.31)*(1.+release*clamp((cz-160.)/2040.,-.23,.18));
    vec2 p=vec2(x-release*12.,cy)*lens;
    return .65448*(p+vec2(0.,-47.+d*d*(1540.+148.*d)));
}

vec2 fil(float u,float z){
    float dir=mod(z,2.)<1.?-1.:1.;
    float i=floor(.5*z);
    float k=h(i+77.*dir),m=h(z+321.),a=h(z+83.);
    float drift=sin(.071*(t-8189.)+m*5.34);
    float intake=s(8189.,8206.)*(1.-s(8207.,8226.));
    float phase=s(8211.,8234.);
    float draw=s(8142.+.63*i,8183.+10.*m);
    vec2 anchor=vec2((110.+129.*k)*dir,-194.+182.*m-14.*intake);
    vec2 flank=vec2((208.+111.*k+32.*drift)*dir,-75.+84.*m-72.*phase);
    vec2 bow=vec2(dir*(185.+172.*k+drift*37.),179.+183.*a-55.*intake);
    vec2 tip=vec2((361.-181.*m+66.*drift)*dir,367.+392.*a);
    vec2 bridge=vec2(dir*(176.+118.*k),-22.+61.*a);
    vec2 initial=cubic(anchor,flank,bow,tip,u);
    vec2 raised=cubic(bridge,bridge+vec2(dir*63.,37.),bridge+vec2(dir*(24.+87.*m),86.),bridge+vec2(dir*67.,98.),u);
    initial=mix(raised,initial,draw);

    bool core=z>=44.;
    float line=core?(z-44.)/17.:i/21.;
    float family=core?floor((z-44.)/3.):floor(mod(i,11.)/3.)+8.*dir;
    float e=h(72.+family),b=h(912.+family),o=h(903.+family);
    float lift=s(8226.+e*6.,8242.+m*5.);
    float delay=2.9*e+1.7*m;
    float fan=core?(line-.5)*2.:dir*(.67+.33*b+.12*(m-.5));
    float right=s(8244.+delay,8260.+delay);
    float driftSide=sin(4.5*e+fan*1.38);
    float arrival=8252.+7.1*o+4.6*a-1.6*abs(fan);
    float dt=max(0.,t-arrival);
    float fall=dt*dt*(5.6+.84*m);
    vec2 root=crown(fan*305.,-522.+107.*fan*fan+32.*m);

    float freeY=-324.+48.*a-lift*(154.+250.*b+102.*m)+fall;
    float freeX=fan*545.+driftSide*105.+34.*(k-.5);
    freeX+=mix(-183.,184.,right)*(.48+.6*e)+53.*(a-.5);
    if(core){
        // Six partings: a long diagonal across the crown, then the fine
        // countercurrent. Catch the tips on the rising air at different times.
        const float spread[6]=float[6](-358.,-74.,143.,-121.,153.,386.);
        const float tension[6]=float[6](-217.,-99.,-176.,127.,-84.,83.);
        const float drag[6]=float[6](51.,98.,152.,214.,131.,84.);
        const float gap[6]=float[6](-112.,-54.,-228.,172.,164.,105.);
        int id=int(family);
        float lock=mod(z-44.,3.)-1.;
        float v=s(8233.+delay,8250.+delay);
        float after=s(8250.+2.*b,8265.+delay);
        freeX=mix(fan*208.,spread[id]+lock*38.+42.*(a-.5),v)
              +drag[id]*(1.-right)*.51+gap[id]*after;
        freeY+=87.*lock+60.*a;
        root+=vec2(11.*lock,21.+34.*k);
        float span=max(9.,root.y-freeY);
        float lean=tension[id]*v+59.*(e-.5)+28.*lock+17.*a;
        lean+=125.*(1.-v)-134.*after;
        vec2 p1=root+vec2((freeX-root.x)*.23+lean,-span*.28);
        vec2 p2=vec2(freeX+(root.x-freeX)*.36+lean*.68+107.*(1.-right),freeY+.34*span);
        return cubic(root,p1,p2,vec2(freeX,freeY),u);
    }
    vec2 end=vec2(freeX,freeY);
    float bowing=dir*(108.+89.*e)+driftSide*91.;
    float bend=bowing-189.*s(8237.+delay,8250.+delay)+165.*s(8254.+delay,8268.+delay);
    float span=max(23.,root.y-freeY);
    vec2 mid1=root+vec2(.23*(freeX-root.x)+bend*.67,-.30*span);
    vec2 mid2=end+vec2(.32*(root.x-freeX)+bend+.18*fan*span,.32*span);
    // The sides catch the gust from below. Their tips travel outside the
    // head silhouette, while the upper part is already carried down.
    float f0=8225.+5.*b+2.*a;
    float a0=s(f0,f0+10.);
    float a1=s(f0+1.,f0+13.);
    float a2=s(f0+2.,f0+16.);
    float a3=s(f0+4.,f0+19.);
    vec2 ap=mix(anchor,root,a0);
    vec2 bp=mix(flank,mid1,a1);
    vec2 cp=mix(bow,mid2,a2)+vec2(196.*dir,83.)*4.*a2*(1.-a2);
    vec2 dp=mix(tip,end,a3)+vec2(dir*(257.+134.*b),0.)*4.*a3*(1.-a3);
    return mix(initial,cubic(ap,bp,cp,dp,u),a0);
}
void main(){
    int j=gl_VertexID%6;
    float z=float(gl_InstanceID);
    float u=(float(gl_VertexID/6)+(j==2||j==4||j==5?1.:0.))/136.;
    float side=j==1||j==3||j==5?1.:-1.;
    vec2 p=fil(u,z);
    vec2 tangent=fil(u+.001,z)-fil(u-.001,z);
    vec2 normal=vec2(tangent.y,-tangent.x)/max(.000001,length(tangent));
    float k=h(z+321.),i=floor(.5*z);
    float shape=pow(max(.00001,sin(3.14159*u)),.77);
    float stage=s(8221.,8244.);
    float envelope=s(8142.+i*.84,8173.+16.*k);
    float width=i<12.?11.+44.*k:mix(1.25+2.*k,5.+10.*k,stage);
    if(z>=44.){
        envelope=s(8229.+3.*k,8241.+2.*h(z));
        width=(mod(z-44.,3.)<1.?44.:21.)+20.*k;
    }
    float taper=pow(max(.00001,1.-u),.83)*(.84+.3*sin(3.4*u+.5));
    float halfWidth=envelope*width*mix(shape,taper*mix(.24,1.,smoothstep(.0,.117,u)),stage);
    p+=normal*halfWidth*side;
    ribbonUV=vec3(u,side,envelope);
    group=z;
    gl_Position=vec4(p*vec2(1./960.,1./540.),.0,1.);
}
