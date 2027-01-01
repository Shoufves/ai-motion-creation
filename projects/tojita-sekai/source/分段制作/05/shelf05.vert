#version 330
//sky05
uniform vec4 cam,ride,wave;
uniform int page,layer;
uniform float side,num;
in vec2 st;
out vec3 vtx;
out vec4 uv;
flat out vec2 tint;
void main(){
    float i=layer==0?0.:floor(st.y*num+.001);
    float v=layer==0?st.y:fract(st.y*num+.001)*2.;
    float a=hash(i*1.93+75.*side),b=hash(i*.41+7.+side*16.),c=hash(i*2.9+55.);
    tint=vec2(a,c);
    float z=st.x*136.-9.;
    float x=-side*(1.43+2.83*sin(z*.121+side)-1.55*side);
    float rad=3.6+sin(.163*z+side)*1.78;
    float s=layer==0?v:b;
    float len=.0,base=s;
    if(layer==1){
        float front=3.+a*107.;
        len=4.+22.*c;
        z=front+st.x*len;
        s=.15+.69*b+(v-.5)*(.022+.147*sq(b))*sin(PI*st.x);
    }
    if(layer==2){
        z=115.*c+st.x*(1.+7.*a);
        s=.12+.78*b+(v-.5)*.005*sin(st.x*PI);
    }
    vec4 g=textureLod(paint,vec2(z*.013+.27*side,s*.64),2.);
    float k=s-.56;
    float fx=layer==0?g.b*.68+g.r*.28:.36+g.b*.22;
    float strength=ss(-12.,17.,z);
    vec2 pt;
    if(page==0){
        float slant=.19*sin(.074*z+side)+side*.23+.38*ss(35.,75.,z);
        float width=.83+4.9*strength+1.79*sin(z*.125+side);
        pt=vec2((s-.52)*26.+6.*sin(z*.089+side*3.)+side*3.,
            side*(width+3.76*sq(k*2.)+1.14*cos(z*.124+side)+2.6*fx));
        pt=rot(slant)*pt;
        if(layer!=0)pt.y-=side*((layer==1?.53:1.)+1.91*c);
        if(layer!=0)pt.x+=side*(a-.36)*5.;
    }else{
        float q=side*(.31+.44*sin(z*.047+side*.7))-.37;
        float dist=side*(5.89+1.74*cos(z*.137)+2.04*fx+sq(s-.47)*7.28);
        if(layer!=0)dist-=side*(.94+2.36*c);
        pt=rot(q)*vec2(dist,(s-.49)*33.+6.15*sin(z*.09)-3.7*side);
        pt.x+=3.31*sin(z*.059);
        pt.y+=side>0.?-3.2:2.93;
    }
    if(layer==1){
        z+=sq(k)*16.;
        pt+=side*vec2(.28*v,.46*v)*sin(PI*st.x);
    }
    if(layer==0)z+=7.16*fx+12.7*sq(k);
    vec2 offset=vec2(1.28*sin(.068*ride.x),.9*sin(.12*ride.x-.31));
    vtx=vec3(pt,z);
    uv=vec4(z,s,v,st.x);
    gl_Position=lens05(vec3(pt-offset,z-ride.x),cam.xy,cam.z,cam.w);
}
