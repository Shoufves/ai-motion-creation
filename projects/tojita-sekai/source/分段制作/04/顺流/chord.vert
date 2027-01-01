#version 330
//common
layout(location=0)in vec2 st;
uniform float hand;
out vec4 uv;
out vec3 W;
out float lift;
float hash(float p){return fract(97.37*sin(65.24*p+17.2));}
void main(){
    // The two lips of the wake and the shearing of the loaded string are in world space.
    float count=slab==1?66.:slab==2?5.:69.;
    float id=floor(st.y*count+.0001);
    float u=st.x,v=slab==0||slab==4?st.y:fract(st.y*count+.0001)*2.;
    float g=hash(id-.83*hand),b=hash(1.31*id+.28*hand);
    float k=action.z;
    float t=f-5030.;
    vec3 p;
    float j=0.;
    if(slab<2){
        float shift=slab==0?.0:g*.12;
        float a=.006+u;
        if(slab==1)a=.014+.86*g+u*(.014+.142*b*b);
        float x=-.24+13.*a;
        vec4 tex=textureLod(foil,vec2((k+x)*.098+.14*hand,.29*a+.27*hand),3.);
        float s=.54+.37*sin(4.81*a+.47*hand+.081*t)+.31*tex.r;
        float l=pow(sin(min(.999,a)*3.14159),.74);
        float width=(.038+.28*x+.42*l)*(.81+.34*tex.g);
        float rid=.03+.67*l*(.78+.29*hand)*s*(.82+.59*ramp(5049.,5055.,f));
        float crest=slab==0?v:.53+.44*b+.46*g;
        float height=rid*(.086+sin(crest*2.3-.21)*.97+.063*tex.b)+.16*ramp(.075,.0,a);
        float z=width*(.18+.65*crest+.23*sin(crest*2.72));
        if(slab==1){
            float h=pow(max(.0,sin(3.14159*u)),.69);
            z+=g*.25*l+(v-.5)*h*.057;
            height+=l*(.47*g*b+.33*h*b+.28*u*g)+(v-.5)*h*(.025+.126*b*b);
        }
        p=vec3(k+x,height,hand*z);
        j=a;
        lift=rid;
    }else if(slab<4){
        // Both half-spans still meet at the middle until the tip has passed their station.
        float row=slab==2?id:g*4.;
        float x=5.15-1.23*row;
        float load=ramp(1.35,-1.34,k-x);
        float strike=ramp(.0,2.33,x-k);
        float open=ramp(5051.26+.29*row,5058.8+.6*row,f);
        float snap=ramp(5052.5+.37*row,5062.+.37*row,f);
        float a=u;
        if(slab==3)a=.022+.89*g+u*(.016+.091*b);
        float span=(hand<.0?6.4:9.2);
        float anchor=hand<.0?1.35:-3.;
        float spread=a+(1.-a)*(.089*strike+.62*snap);
        float l=sin(3.14159*a);
        float z=span*spread;
        float y=.061+.008*row+pow(a,.91)*(.52+.14*row)+(.67+.09*row)*l;
        float tension=load*(1.-open);
        x=mix(x,anchor,a*a)+(.25+min(.0,k-x))*tension*pow(1.-a,1.3);
        x+=l*(.27*hand-.37*row);
        y+=.146*l*load-.115*strike*(1.-a);
        y*=mix(.38,1.,ramp(.0,.25,a));
        float peel=open*(1.-a)*(.88+.41*row);
        y+=peel*(3.34+.81*hand+5.*snap);
        z+=peel*(1.12+.45*row);
        x+=peel*(.63+.15*hand);
        y+=open*(.93+1.91*a)*a;
        float radius=(row<.5?.089:row<1.1?.023:row<2.3?.143:row<3.5?.058:.18);
        radius*=(.57+.66*l+.54*load+.44*open)*ramp(1.,.85,a)*(.31+.69*ramp(.0,.16,a));
        if(slab==2){
            x+=radius*(v-.5)*cos(a*3.3+row);
            y+=radius*(v-.5)*(1.2+.3*hand);
        }else{
            float ht=sin(u*3.14159);
            y+=load*(ht*(.06+b*b*.23)+.42*b*a+.2*g)+(v-.5)*ht*(.011+.092*g);
            x+=load*(.17+.47*b)*u;
            z+=.31*b*load;
        }
        p=vec3(x,y,hand*z);
        j=row;
        lift=load;
    }else{
        float theta=6.283185*v;
        float shape=pow(max(0.,sin(3.14159*pow(u,.63))),.76)*(1.-.53*u);
        float leap=ramp(5049.,5055.,f)-ramp(5055.,5068.,f);
        vec3 body=vec3(1.66*(u-.54)-.05*sin(theta)*shape,.19*(1.-u)+shape*(.32*sin(theta)-.16),
            shape*(.363*cos(theta)-.125*sin(theta)));
        body.yz=rot(-31.+19.*leap+30.*ramp(5034.,5047.,f)+11.*sin(.092*t))*body.yz;
        body.xy=rot(3.-6.*leap)*body.xy;
        float turn=ramp(5039.,5052.,f);
        body.xz=rot(8.*turn+11.*leap+10.*sin(.086*t)*turn)*body.xz;
        p=vec3(k-.32,.387+.22*turn+.31*leap+.042*sin(.31*t),.0)+body*(.98+.39*turn);
        j=sin(theta);
        lift=cos(theta);
    }
    uv=vec4(u,v,j,g);
    W=p;
    gl_Position=project(p);
}
