#version 330
//sky05
uniform vec4 view,pulse;
uniform int cel;
in vec2 st;
out vec2 uv;
out vec2 plane;
out float sweep;
void main(){
    vec2 p=st*vec2(1152.,1728.);
    uv=st;
    float wind=pulse.x;
    float t=pulse.y;
    float clk=ss(6878.,6906.,f);
    float cloth=ss(566.,1035.,p.y);
    float h=ss(210.,580.,p.y);
    float tip=ss(711.,1492.,p.y);
    float tilt=.043*sin(t*.62-.11)-.031;
    float fold=0.;
    if(cel==1){
        // Heel lines diverge in zero gravity. The weight does not swing the pelvis.
        float leg=ss(585.,652.,p.x);
        p.y-=129.;
        vec2 foot=vec2(mix(543.,666.,leg),1406.);
        p=foot+rot((.38+.19*leg)*ss(1291.,1493.,p.y))*(p-foot);
        p.x+=tip*(mix(-25.,18.,leg)+31.*sin(.49*t-2.-leg*1.2)-63.);
        p.y-=tip*leg*(42.+14.*cos(.47*t));
    }else if(cel==3||cel==0){
        vec2 q=p-vec2(643.,566.);
        float heat=wind+.11*sin(t*.86-.52*cloth);
        p.x-=cloth*(q.x*.17+38.*heat)+cloth*17.*sin(.81*t+.008*p.x-2.);
        p.y-=max(q.y,0.)*.28+cloth*(heat*max(0.,-q.x)*.165+11.*sin(t-.017*q.x));
        fold=cloth*sin(t*.6-.035*q.x);
    }else if(cel==4){
        vec2 piv=vec2(723.,317.);
        p=piv+rot(-(.034+.071*clk+.054*sin(t*.64-1.4))*ss(286.,519.,p.y))*(p-piv);
    }else if(cel==2){
        p.x+=ss(482.,746.,p.y)*48.*ss(561.,491.,p.x);
    }
    // Divide the floating locks by their distance down the shaft, not a common rotation.
    if(cel>=5){
        float off=cel==5?-.104:cel==6?.071:cel==7?.0:.048;
        vec2 pivot=vec2(585.,172.);
        vec2 d=p-pivot;
        float along=length(d*vec2(.81,1.));
        float k=ss(79.,477.,along);
        float bend=ss(62.,272.,along)*ss(129.,263.,p.y+.44*max(0.,491.-p.x));
        float pitch=wind*(.96+.06*k)+.04-.19*(1.-clk);
        float b=(pitch+off+.093*sin(.66*t+off*5.-k*2.34))*bend;
        p=pivot+rot(b)*d;
        p+=k*vec2(8.*sin(t+off-3.*k),27.*sin(t*.86+3.7*off-3.6*k));
        p.x+=k*.073*along;
        p.y-=k*wind*27.;
        fold=k*sin(t-.001*p.x+off);
    }
    vec2 neck=vec2(615.,263.);
    float nod=ss(428.,241.,p.y)*(tilt*.78-.016);
    p=neck+rot(nod)*(p-neck);
    p-=vec2(595.,78.);
    p=rot(view.w)*p;
    vec2 v=view.xy+p*vec2(.5625,1.)*view.z*.001;
    sweep=fold;
    plane=v;
    gl_Position=vec4(2.*v.x-1.,1.-2.*v.y,.2,1.);
}
