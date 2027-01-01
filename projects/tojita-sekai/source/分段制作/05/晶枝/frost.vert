#version 330
//sky05
uniform vec4 cam,ride;
uniform vec2 subpixel;
uniform int locus;
uniform float index;
in vec3 stem;
in vec4 facet;
in vec4 cutInfo;
out vec4 vein;
out vec4 kind;
out float distanceZ;
flat out vec2 dye;

vec4 thicket(float i) {
    float a=hash(i*23.+3.), b=hash(i+103.);
    float side=mod(i,2.)<1.?1.:-1.;
    float z=i*3.71+2.37*a-ride.x+2.6;
    float r=8.+9.4*b;
    float phase=i*1.3+.45*ride.y;
    float angle=.26*side+sin(phase)*.48+1.26;
    // Put each base on its own side of the pass. Beyond the shoulder the
    // anchoring stem continues into the bank instead of ending in midair.
    vec2 q=-side*(stem.xy-.5);
    vec2 p=rot(angle)*(q*vec2(1.23,1.74)*r);
    p+=vec2(side*(1.9+.35*r),side*(1.6+2.41*a));
    p+=rot(.79)*vec2(sin(phase)*2.1,.13*z);
    z+=3.*q.x+2.9*sin(3.*clamp(q.y,-.5,.5))+.78*clamp(q.y,-.5,.5)*q.x;
    z+=1.18*r*stem.z;
    distanceZ=z;
    dye=vec2(side,a);
    return lens05(vec3(p,z),cam.xy,cam.z,cam.w);
}

vec4 outcrop(float i) {
    // Invert the original ledge projection. Below the ice rim the foot
    // plunges into the rock, including the front face of the broadest stem.
    float a=hash(i+7.),b=hash(i*2.3+.63);
    float off=mod(i,4.)<2.?-1.:1.;
    float side=mod(i,2.)*2.-1.;
    float link=.57-.18*sq(ride.y);
    float bed=(stem.y-.917)*(.126+.11*a+.048*b);
    float v=link+bed;
    float u=.49+off*(.052+.03*a+.066*step(.5,b))+(stem.x-.49-bed*.37*off)/3.74;
    u-=.17*(v-.57)*(.5-b);
    float z=1.7+i*3.04-ride.x+.74*b;
    float r=7.+11.*a;
    float x=(u-.5)*r*3.35;
    float peak=abs(fract(3.2*u+.071*b)-.5);
    float y=side*(1.8+1.7*b+sq(u-.47)*r*4.11+bed*r*1.23+peak*.6);
    vec2 p=rot(.39-.67*ride.y+.97*(a-.5))*vec2(x,y);
    z+=4.61*sq(u-.31)+x*(a-.49)*.59;
    z+=r*(stem.z*.41+.61*(bed-.057));
    distanceZ=z;
    dye=vec2(mod(i,3.)>.5?1.:-1.,a);
    return lens05(vec3(p,z),cam.xy,cam.z,cam.w);
}

vec4 crossing(){
    float a=ss(5672.,5683.,f);
    float j=max(0.,(f-5683.)/9.);
    vec2 centre=vec2(-.08+2.99*(1.-a)+.74*j+5.8*j*j*j,-.088-.14*j-4.07*j*j*j);
    vec2 q=(stem.xy-.482)*vec2(2.,-2.)+vec2(0.,.259198+.192*j);
    float scale=2.33+2.587785*a+1.5*j+1.58*j*j;
    vec2 p=rot(-.36-.26*(1.-a)+.16*j)*q*scale+centre;
    dye=vec2(1.,.42);
    distanceZ=1.;
    return vec4(p.x*.5625,p.y,stem.z*3.,1.);
}
void main(){
    vein=facet;
    kind=cutInfo;
    if(locus==0)gl_Position=thicket(index);
    else if(locus==1)gl_Position=outcrop(index);
    else gl_Position=crossing();
    gl_Position.xy+=subpixel*gl_Position.w;
}
