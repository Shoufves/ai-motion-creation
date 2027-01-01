#version 330
//sky05
//paper
in vec2 screen;
uniform vec4 cam,ride,wave;
uniform int page;
uniform sampler2D city;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    vec2 q=p*vec2(.22,-.37)+vec2(.49+.001*ride.x,.54);
    vec4 a=texture(paint,q*1.47);
    vec4 b=texture(filament,q-.19*a.rr);
    // The flat painting ends above the old oblique frustum. Fit the full
    // F5895..5929 sweep in it, keeping the pigment coordinates independent.
    vec2 cityUV=q+vec2(.0018*ride.x,.0);
    if(page==1)cityUV=p*vec2(.174,-.254)+vec2(.413+.001*ride.x,.463);
    vec4 cc=texture(city,cityUV);
    float h=p.y+.197*p.x*p.x-.12*p.x+.23*(b.g-.52);
    float d=length(p);
    float t=.31*a.g+.24*a.r+.32*b.g+.17*b.b;
    vec3 paper=lightroom(p*.14);
    vec3 c=mix(paper,chalk(.19+.76*t),ss(.81,.01,abs(h)));
    if(page==0){
        float e=length(p-vec2(.32,-3.46))-3.14;
        float depth=ss(-.39,.29,e+.25*a.g);
        c=mix(c,mix(blue,Prussian,ss(.47,.54,t)),1.-depth);
        if(e<-.1&&cc.r>.69&&max(abs(cityUV.x-.5),abs(cityUV.y-.5))<.49)c=mix(blue,fog,.8*cc.g);
        if(e<.27&&t>.64)c=milk;
        if(abs(e+.14)<.02)c=signal;
        float core=.71-.28*ss(.53,2.12,ride.z);
        if(d<core){
            float r=ss(.4,.79,cc.r+.083*b.r);
            vec3 spot=mix(Prussian,mix(dusk,milk,r),ss(.1,.91,r+pin(screen,.167)*.24));
            c=mix(spot,mix(blue,azure,.7*cc.r),ss(.86,1.85,ride.z));
        }
    }else if(page==1){
        float sun=length(p-vec2(.07,-.33))-.46;
        float shade=ss(.37,.72,t*.5+.6*cc.g);
        c=mix(paper,mix(dusk,Prussian,shade),ss(.82,.01,abs(h)));
        if(sun<0.)c=milk;
        if(h<-.18)c=mix(chalk(.34+.37*t),milk,ss(.57,.72,cc.g));
        if(abs(h+.12)<.026)c=copper;
        if(abs(h+.206)<.013&&p.x>-.32)c=signal;
    }else if(page==2){
        vec2 v=p-vec2(.38,.11);
        float axis=atan(v.y,v.x);
        float r=length(v);
        float limb=abs(sin(axis*3.+.37*ride.w));
        c=mix(paper,chalk(.8*t),ss(.56,.18,abs(h)));
        if(r>1.2&&limb>.47&&t>.43)c=milk;
        if(cc.r>.68&&abs(h)<.85&&max(abs(cityUV.x-.5),abs(cityUV.y-.5))<.49)c=blue;
        if(r<.83+.04*t)c=lightroom(v);
        if(abs(r-.86)<.018&&v.y>.0)c=blue;
    }else{
        vec2 w=rot(.47)*p;
        float ed=w.x-.36*sin(4.*w.y+ride.y*1.97)+.49*(b.g-.54);
        c=mix(paper,chalk(.08+.64*t),ss(1.32,.16,abs(ed)));
        c=mix(c,blue,.8*ss(.54,.0,d));
        float pressure=ss(5991.,5996.,f)*ss(6015.,6006.,f);
        if(pressure>.01){
            float f0=abs(w.y-.2*sin(w.x*2.)-.1*a.r);
            c=mix(c,mix(Prussian,milk,ss(.06,.12,f0)),pressure);
        }
        c+=vec3(.26,.51,.72)*exp(-8.*d);
        if(f>=6014.&&abs(ed)<.24+.08*t)c=Prussian;
    }
    color=vec4(c,1.);
}
