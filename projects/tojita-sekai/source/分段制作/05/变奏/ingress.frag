#version 330
uniform sampler2D live, strike, foil, stone;
uniform vec4 view;
uniform int section;
uniform float f, speed;
in vec2 screen;
out vec4 color;

const vec3 milk=vec3(.996,.995,.972), pale=vec3(.72,.91,1.);
const vec3 blue=vec3(.026,.19,.926), night=vec3(.003,.025,.183);
const vec3 mint=vec3(.03,.92,.766), rose=vec3(.98,.039,.326);
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float s(float a,float b,float x){
    float t=clamp((x-a)/(b-a),0.,1.);
    return t*t*(3.-2.*t);
}
float line(float x,float w){
    float aa=clamp(fwidth(x)*.67,.00091,.014);
    return s(w+aa,w-aa,abs(x));
}
vec2 uv(vec2 p){return .5+p*vec2(.28125,.5);}
float sun(vec2 p){
    vec2 q=sqrt(abs(p));
    return (q.x+q.y)*(q.x+q.y);
}

// Slivers of an eclipsed rim shear past the distant, stationary eclipse.
vec3 transit(vec3 c,vec2 p,vec3 grain){
    float t=view.z;
    for(int i=0;i<3;i++){
        float j=float(i);
        float d=2.03-t+.64*j;
        if(d<.33)continue;
        vec2 v=rot(.36+.35*j)*p;
        float w=1.28/d;
        float side=i==1?-1.:1.;
        float y=side*v.y+.076*v.x*v.x;
        float a=.64*w+.105*v.x;
        float chord=(y-a)*d;
        float span=s(.47,.79,length(p))*s(.0,.65,t)*s(.22,.56,abs(v.x));
        if(i==2)span*=s(1.,5.,view.w);
        vec3 accent=i==1?rose:mint;
        float fine=sin(41.*v.x/max(.24,w)+6.*t);
        float key=chord+.009*(grain.r-.45);
        c=mix(c,blue,span*line(key,.038));
        c=mix(c,milk,span*line(key,.023));
        c=mix(c,accent,span*line(key-.071,.011));
        c=mix(c,night,span*line(key+.066,.006)*s(.0,.18,fine));
    }
    return c;
}

// Each strip is a tapered section of a curved stellar arm. Inverse depth
// makes the tip leave first and the engraving overtake it at close approach.
vec3 flyby(vec3 c,vec2 p,vec3 grain,float dt){
    float travel=view.z+dt*speed;
    float near=section==1?.68:section==2?.52:.61;
    float r=length(p);
    if(r<.29)return c;
    float age=section==1?f-6106.:section==2?f-6176.:f-6247.;
    age+=dt;
    float k=s(.0,1.7,age)*s(.2,3.8,view.w);
    float cycle=section==1?1.24:section==2?.971:.816;
    float head=floor((travel+.89)/cycle);
    for(int i=0;i<5;i++){
        float j=head-float(i);
        float a=travel-j*cycle;
        float side=mod(j,2.)<1.?-1.:1.;
        float angle;
        if(section==1)angle=.126+2.54*j;
        else if(section==2)angle=1.38+.046*age+3.12*j+.41*sin(j*2.1);
        else angle=-.245+.052*age+3.16*j+.49*cos(j*2.46);
        vec2 local=rot(-angle)*p;
        float curl=section==1?.034:side*(.132+.133*sin(j*2.71));
        float x=local.x;
        if(x<.12)continue;
        float y=local.y-curl*x*(x-.39);
        // Several adjacent ribbons occupy different depths, not copies
        // of a screen-space zoom. Only the foremost one prints solid ink.
        float tip=2.17-a;
        float depth=1.13/x;
        float z=depth-tip;
        if(z<-.18||z>2.3)continue;
        float u=s(.07,1.98,z);
        float width=section==1?.068:section==2?.134:.162;
        width*=.71+.26*sin(j*2.07);
        float lead=s(-.15,.265,z);
        float span=width*(1.-u)*lead;
        float v=y*depth-side*(.036*z*z+.037*sin(3.1*z+.72*j));
        float outline=abs(v)-span;
        float run=k*s(-.83,-.195,a)*s(-.15,.043,z)*s(1.99,.841,z)*s(near-.315,near+.128,r);
        float brush=grain.r-.53;
        vec3 dye=side<0.?mint:rose;
        float scale=(1.+.33*x);
        float seam=outline+.026*brush;
        vec2 cell=vec2(z*(3.84+.89*sin(j))+.65*j,.46*v/max(.005,span));
        float sun0=sun(vec2((fract(cell.x)-.5)*1.38,cell.y));
        vec3 rim=section==1?blue:night;
        vec3 strip=mix(rim,blue,.5+.44*sin(34.*v+1.33*j));
        vec3 marble=texture(stone,vec2(.5)+vec2(.19*v,.37*z)).rgb;
        if(section==1)strip=mix(pale,blue,step(.5,marble.g+.15*brush));
        if(section>1)strip=mix(strip,mix(blue,dye,step(.52,marble.g+.24*brush)),.26+.55*step(2.,mod(j,4.)));
        float signet=section==1?.0:s(.62,.528,sun0);
        strip=mix(strip,milk,signet);
        strip=mix(strip,dye,signet*s(.268,.209,sun0));
        if(mod(j,4.)<1.&&section==3)strip=mix(milk,strip,s(.017,.022,abs(v)));
        float rib=run*s(.0,.38,lead);
        c=mix(c,dye,rib*line(seam-.032,.012));
        c=mix(c,milk,rib*line(seam-.009,.01));
        c=mix(c,strip,run*s(.003,-.009,seam));
        c=mix(c,milk,run*line(outline+.021,.005));
        float edge=v-side*(span+.072+.042*z+.034*sin(2.61*z+.87*j));
        c=mix(c,blue,run*line(edge,.008));
        c=mix(c,dye,run*line(edge-.039,.005));
        float fine=(v+side*(span+.095+.068*cos(3.*z+.47*j)))*scale;
        c=mix(c,milk,run*line(fine,.028));
        c=mix(c,rim,run*line(fine,.008));
        float feather=(v-side*(.071+.063*z+.045*sin(5.*z)))*1.07;
        c=mix(c,dye,.61*run*line(feather,.004));
        c=mix(c,blue,.48*run*line(feather+.039,.007));
        float ink=step(.1,sin(11.*j+136.*z));
        c=mix(c,night,run*line(feather-.056,.013)*ink);
    }
    return c;
}

// The score stops at impact, never before. Fold the moving sky into the
// actual die, using its own disc, four-point aperture or individual staves.
vec3 catchPlate(vec3 c,vec2 p,vec3 grain){
    float t=(6.-view.w)/6.;
    vec3 print0=texture(strike,uv(p)).rgb;
    float nick=.021*(grain.r-.53);
    if(section==0){
        vec2 q=p-vec2(.0,.122);
        float r=length(q);
        vec2 v=rot(-.071)*q;
        float bite=abs(v.y-.035*v.x*v.x)-.279*pow(t,1.53);
        float mask=s(.55,.59,r);
        c=mix(c,print0,mask*s(.012,-.006,bite+nick));
    }else if(section==1){
        vec2 q=rot(-.041)*(p-vec2(.197,.186));
        float edge=sun(q*vec2(1.34,.89))-(.031+.79*t*t);
        c=mix(c,print0,s(.024,-.006,edge+nick));
    }else{
        vec2 v=rot(-.182)*(p-vec2(-.104,.199));
        float b=v.x+.27*v.y;
        float col=floor(b/.394+.5);
        float stripe=fract(b/.394+.5)-.5;
        float h=abs(col);
        float shift=clamp(t*1.147-.048*h,.0,1.);
        float d=abs(stripe)-.49*pow(shift,2.31)+nick;
        float skew=v.y*sign(col)+.19*col+.08*sin(v.y*4.);
        float cut=abs(skew)-(.24+1.66*t+.29*shift);
        float press=s(.009,-.008,d)*s(.09,.0,cut)*step(.1,h);
        c=mix(c,print0,press);
        c=mix(c,col<.0?rose:mint,line(d-.024,.013)*step(.1,h)*s(.06,.0,cut)*s(.0,.5,shift));
        float area=sun(vec2(.65*b,.83*v.y))-.648*pow(t,1.38);
        c=mix(c,print0,s(.022,-.007,area));
        c=mix(c,milk,line(area,.013));
    }
    return c;
}
void main(){
    vec3 c=texture(live,uv(screen)).rgb;
    vec3 grain=texture(foil,screen*vec2(1.15,1.73)).rgb;
    vec2 p=screen-view.xy;
    if(section==0)c=transit(c,p,grain);
    else{
        vec3 field=c;
        c=flyby(field,p,grain,0.);
        if(section>1&&length(p)>.33){
            float shutter=mix(.019,.056,s(.46,1.72,length(p)));
            vec3 light=c*.51;
            for(int i=1;i<8;i++){
                float dt=-float(i)*shutter;
                light+=flyby(field,p,grain,dt)*(.11-float(i)*.01);
            }
            c=light;
        }
    }
    if(section<3&&view.w<=5.)c=catchPlate(c,screen,grain);
    color=vec4(c,1.);
}
