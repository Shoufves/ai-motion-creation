#version 330
//common
layout(location=0)in vec2 st;
uniform vec4 land,beat;
out vec4 relief,zone;
out vec3 world;
out vec2 screenPos;
const float pi=3.14159265;
float h(float p){return fract(sin(41.237*p+.01894)*1348.416);}
void main(){
    float u=st.x,v=st.y;
    float s=land.x,keel=action.z;
    float br=action.y;
    screenPos=(st-.5)*vec2(3.55555556,2.);
    zone=vec4(0.);
    relief=vec4(st,0.,0.);
    world=vec3(0.);
    if(slab==0){gl_Position=vec4(st*2.-1.,.99999,1.);return;}
    vec3 p;
    if(slab==1||slab==2){
        // One continuous tear in the water. The lip rolls out to the side; the sea beyond stays level.
        float i=slab==1?0.:floor(v*8.+.0001);
        float j=slab==1?v:fract(v*8.+.0001)*2.;
        float k=(u-.247)*1.4;
        float ahead=23.*k+109.*k*abs(k)+233.*k*k*k+1260.*pow(max(.0,k),10.);
#ifdef WINDWARD
        if(slab==1)ahead-=625.*sq(1.-ramp(.0,.19,u));
#endif
        float x=keel+ahead;
        float dist=max(.0,ahead);
        float push=ramp(-.12,2.,ahead);
        float offset=sin(x*.156+s)*.064+.025*sin(.817*x);
        float e=(.32+dist*(.172+.061*br)+.61*sqrt(dist))*(1.+offset);
        float far=1.-ramp(46.,273.,dist);
        float core=push*br*(.23+.073*dist+1.34*sqrt(dist+.05))*(.34+.66*far);
        float amp=1.+far*(.13*sin(.25*x+.3*s)+.07*sin(.713*x+.74*s))+.091*s;
        float rise=core*amp;
        float trough=core*.47;
        float lip=slab==1?v:.591+.21*j+.023*i;
        float b=ramp(.0,.584,lip);
        float roll=sin(pi*ramp(.15,.953,lip));
        vec4 stain=textureLod(foil,vec2(.022*x,.18*lip+.28*s),3.4);
        float z=e*(b*.77+.93*lip*lip-.21*roll)+.331*lip;
        z=mix(z,dist*(.21+.061*br)*(.77*b+.93*lip*lip-.21*roll),1.-far);
        float y=-trough*(1.-b)+rise*roll*roll*roll*(.83+.33*stain.a);
        z+=push*rise*(.18*sin(lip*5.36)-.08*stain.b)*roll;
        float out0=ramp(.781,1.,lip);
#ifdef WINDWARD
        z+=out0*out0*(126.+596.*out0*out0);
#else
        z+=out0*out0*210.;
#endif
        y+=(stain.r-.42)*(.08+1.21*roll*br*push)*push*far;
        if(slab==2){
            float crest=ramp(0.,.11,j);
            float h0=sin(j*pi);
            float r=sin(x*.31+i+.32*s);
            z=e*(.82+.34*j)+rise*(.17*j+.061*i+.36*crest);
            y=rise*(.72+.14*r+.08*stain.b+.061*float(i))+core*(.19*sin(j*pi)+.41*j-.14*i);
            y+=rise*(.07*r+.036)*h0;
            x+=j*rise*(.13*sin(i+2.)+.09);
        }
        p=vec3(x,y,s*z);
        relief=vec4(u,j,ahead,i);
        zone=vec4(push,roll,rise,s);
    }else if(slab==3){
        // Faceted headlands of old, drowned white masonry. Unequal openings face the travelling crack.
        float i=floor(v*land.z+.0001);
        float vv=fract(v*land.z+.0001)*2.;
        float b=h(i-.4+land.w);
        float d=h(2.417*i+land.w);
        float az=pi*2.*h(i*1.721+land.w);
        float k=pow(d,.63);
        vec2 corner=vec2(cos(az),sin(az))*vec2(1.54,1.)*k;
        float size=land.y;
        float rise=.142+.44*(1.-d)+.09*sin(1.7*az);
        rise+=pow(b,6.)*(1.27-.69*k)+.09*h(i+34.);
        if(i<1.){corner=vec2(.0);rise=1.08+.51*h(land.w);}
        vec2 pivot=beat.xy+corner*size;
        float ty=vv*1.28;
        float wall=min(1.,ty);
        float cap=1.-ramp(1.,1.28,ty);
        float angle=pi*2.*u+.785398;
        float w=(.048+.123*h(i*.19-3.)+.164*(i<1.?1.:0.))*size;
        float breadth=(.31+.74*pow(1.-wall,3.)+.13*ramp(.71,.9,wall))*cap;
        vec2 shaft=vec2(cos(angle)*2.21,sin(angle)*.62)*w*breadth;
        shaft.x-=size*rise*(.36*wall-.66*wall*wall*wall+(.23+.12*s)*wall);
        shaft.y+=size*rise*.19*wall*wall*s;
        shaft=rot(beat.z)*shaft;
        vec2 xz=pivot+shaft;
        float y=-.16+wall*size*rise;
        y+=.16*size*rise*ramp(.94,1.28,ty)+size*cos(angle)*.062*cap*wall;
        p=vec3(xz.x,y,xz.y);
        relief=vec4(u,ty,i,b);
        zone=vec4(size,w,pivot);
    }else if(slab==4){
        // Cloud relief on actual layers above the breakers.
        vec2 a=st*2.-1.;
        p=vec3(beat.x+land.y*a.x,beat.y+land.z*a.y,beat.z);
        p.y+=.15*land.z*a.x;
        relief=vec4(u,1.-v,land.w,s);
    }else if(slab==5){
        float i=floor(v*156.+.0001);
        float j=fract(v*156.+.0001)*2.;
        float ph=h(i*.442+s);
        float tt=fract(.0075*f+ph);
        float life=fract(.053*f+h(i+3.47*s));
        float power=pow(tt,.91);
        float a=h(i-.363+s);
        float m=ramp(1.,.78,life)*ramp(.0,.17,life);
        float x=1.63+90.*tt*tt;
        float ht=br*(.15+.071*x+.96*sqrt(x));
        float advance=life*m*ht;
        float edge=(j-.5)*sin(u*pi)*(.009+.029*a)*ht*m;
        float z=.39+.19*x+.52*sqrt(x)+advance*.99+edge+u*m*ht*.34;
        float y=ht*(.7+.45*a+life*(1.43-1.15*life)+.12*u)+edge*.52;
        p=vec3(keel+x+u*m*ht*(.12+1.43*a),y,s*z);
        relief=vec4(u,j,i,a);
    }else{
        float d=.5-.5*cos(pi*u);
        float ang=pi*2.*v;
        float w=pow(max(0.,sin(pi*pow(d,.61))),.81)*(1.-.64*d);
        vec3 local=vec3(d-.5-.089*w*sin(ang),.136*(1.-d)+(.244*sin(ang)-.261)*w,
           (.14*cos(ang)-.12*sq(sin(ang)))*w);
        local.yz=rot(beat.x)*local.yz;
        local.xy=rot(beat.y)*local.xy;
        p=vec3(keel-.34*beat.z,.39*beat.z,.0)+local*beat.z;
        relief=vec4(d,sin(ang),cos(ang),w);
    }
    world=p;
#ifdef WINDWARD
    p=edged(p);
#endif
    gl_Position=project(p);
    gl_Position.z=gl_Position.w-.29;
}
