// A printed vault folds into the wake. One side peels as strips; the other
// side breaks into scraps of the picture that had once been printed there.
vec3 wake(vec3 base,vec2 q,float width,float speed){
    float x=-q.x;
    float y=q.y-.069*sq(x);
    float lint=dust(vec2(.41*x-speed*.32,1.61*y));
    float g=cloud(vec2(.39*x-.74*speed,.64-.83*y));
    float r=cotton(vec2(.24*x-.36*speed,.71-.46*y));
    float side=smoothSign(x);
    float w=(.007+.079*x+.042*sq(x))*width;
    float u=y+w*.36*lint;
    vec3 plume=print3(.17+.42*r+.39*g+.34*lint,lead,china,white);
    vec3 col=mix(base,plume,stroke(u,w)*side);
    col=mix(col,mint,stroke(u-.71*w,.013)*side);
    col=mix(col,white,stroke(u+.17*w,.007+.013*x)*side);
    col=mix(col,ice,stroke(u+w,.007)*side);
    return col;
}

vec3 tear(){
    float a=mark(48.),b=mark(49.),c=mark(50.),d=mark(51.);
    float t=phase(8705.,8740.);
    float flow=.37*a+.44*b+.69*c+.79*d+.77*t;
    float angle=.79+.31*a-.39*b-.31*c+.29*d;
    vec2 pivot=vec2(.06-.29*a+.64*b+.13*c-.42*d,.05+.17*a-.14*b-.32*c+.27*d);
    vec2 q=rot(pos-pivot,angle);
    float x=q.x;
    float y=q.y-.17*sq(x)+.07*x;
    vec2 uv=vec2(.47+.26*x+.17*flow,.81-.34*y);
    float g=cloud(uv);
    float ice0=cotton(uv);
    float ink0=stone(uv);
    float grit=dust(vec2(.17*x+.64*flow,.34*y));
    vec3 col=print3(.09+.34*g+.26*ink0+.31*grit,ink,lead,cobalt);
    float seam=abs(y)-.49-.16*x-.071*sq(x)-.19*a-.21*b-.21*c;
    vec3 far=print3(.14+.49*g+.37*ice0,china,ice,vellum);
    col=mix(col,far,smoothSign(seam+.11*grit));
    for(int i=12;i>=0;i--){
        float j=float(i);
        float z=i%2==0?-1.:1.;
        float seed=hash(j+.76);
        float ride=flow*(.53+.26*seed);
        float u=x+ride-j*.23+.83;
        float curl=y*z+.13*u-.36-.34*sq(u)+.14*x;
        float tip=max(.0,1.-.61*abs(u));
        float w=tip*(.079+.24*seed);
        float inked=abs(curl-.21*seed)-w;
        float stroke0=dust(vec2(u*.54,curl*.91));
        vec2 face0=vec2(.43+.29*u+.13*j,.69+.69*curl);
        vec4 reverse=texture(town,flip(face0));
        float wall=texture(slope,flip(face0)).r;
        vec3 sheet=print3(.17+.41*wall+.34*ice0+.21*stroke0,ink,cobalt,white);
        sheet=mix(sheet,print3(reverse.r,ink,lead,white),reverse.a);
        sheet=mix(sheet,ink,stroke(inked+.024,.029));
        sheet=mix(sheet,i%3==1?mint:vellum,stroke(inked+.057,.009));
        float gate=smoothSign(-inked+.041*stroke0)*smoothSign(tip-.007);
        col=mix(col,sheet,gate);
    }
    for(int i=0;i<23;i++){
        float j=float(i);
        float side=i%2==0?-1.:1.;
        float rand=hash(j+.51);
        float reach=(.32+.47*hash(j+.71));
        float spin=.19+.27*flow*rand+.13*rand;
        float h=phase(8703.+.87*j,8719.+.89*j);
        vec2 centre=vec2(-3.45*h+.83*rand+.57,side*(.18+.46*rand+.81*sq(h)));
        vec2 p=rot(q-centre,spin*side);
        float pitch=abs(p.y)-(.037+.021*rand)*max(.0,1.-abs(p.x)/reach);
        float chip=smoothSign(-pitch)*smoothSign(reach-abs(p.x))*smoothstep(.0,.18,h);
        vec3 colour= i%7==0?mint:(i%5==0?lead:vellum);
        col=mix(col,colour,chip);
    }
    col=wake(col,q,.81+.51*a-.21*b+.78*c,flow);
    return spark(col,q,.109-.051*a+.12*b-.06*c+.027*d,.19,1.47);
}

vec3 bank(){
    float a=mark(52.),b=mark(53.),c=mark(54.),d=mark(55.);
    float t=phase(8740.,8775.);
    float slip=drive(8775.,7.);
    float travel=.21*a+.44*b+.64*c+.57*d+1.84*t+.56*slip;
    float turn=.62-.41*a+.39*b+.31*c+.11*d;
    vec2 target=vec2(.18-.36*a+.27*b+.31*c-.49*d,-.08+.41*a-.12*b-.49*c-.31*d);
    vec2 q=rot(pos-target,turn);
    float x=q.x;
    float y=q.y;
    vec2 uv=vec2(.47+.21*x-.061*travel,.74-.41*y);
    float g=cloud(uv);
    float ink0=stone(uv);
    vec2 approach=rot(pos-vec2(.56888889,.49),.50962634);
    float sliver=approach.y+.16*sq(approach.x)/(.48+.09*slip);
    float reveal=smoothstep(8742.,8775.,f);
    vec3 col=print3(.12+.34*g+.39*ink0,ink,lead,china);
    col=mix(col,ice,stroke(sliver,.009)*reveal);
    col=mix(col,mint,stroke(sliver+.011,.005)*reveal);
    col=mix(col,vermilion,stroke(sliver-.012,.004)*reveal);
    col+=vec3(.17,.24,.29)*exp(-11.*abs(sliver))*reveal;
    // A series of painted cloud cut-outs with dissimilar arches. All have
    // the same vanishing point but the bright side turns to shadow in flight.
    vec2 eye=q-vec2(.66,.075);
    for(int i=9;i>=0;i--){
        float j=float(i);
        float depth=.56+.46*j-travel;
        if(depth<.019)continue;
        float side=i%2==0?-1.:1.;
        float phase0=.54*hash(j+.43);
        vec2 p=rot(eye,.21*sin(.74*j+.41*travel))*depth/1.64;
        float h=side*p.y-.39-.094*p.x+.29*sq(p.x)-.14*phase0;
        vec2 plane=vec2(.41+.41*p.x+.33*j,.77-.61*h);
        float cloud0=cloud(plane);
        float cotton0=cotton(plane+vec2(.37,.24));
        float dry=dust(vec2(p.x*.43,h*.86));
        float edges=h-.28*(.42-cloud0)-.061*dry;
        float lit=.57-.27*reveal-.26*smoothstep(.74,2.39,depth);
        vec3 face=print3(.41*cloud0+.32*cotton0+.29*dry+.51*lit,lead,china,white);
        vec3 snow=print3(.29+.58*cloud0+.27*cotton0,china,ice,vellum);
        face=mix(face,snow,smoothstep(.19,.71,h)*.61);
        face=mix(face,vellum,stroke(edges-.021,.023)*.84);
        face=mix(face,mint,stroke(edges-.084,.007)*.54);
        col=mix(col,face,smoothSign(edges)*.94);
    }
    col=mix(col,lead,.39*exp(-5.*dot(q,q)));
    col=wake(col,q,1.14+.78*a-.61*b-.43*c,travel);
    return spark(col,q,.119+.071*a-.073*b-.042*c+.072*d,.13,1.41);
}
void main(){
    if(f<8740.)finish(tear());
    else finish(bank());
}
