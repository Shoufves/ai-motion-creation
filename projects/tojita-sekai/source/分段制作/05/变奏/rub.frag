#version 330
//sky05
//paper
in vec2 screen;
uniform sampler2D negative,forest;
uniform vec4 cam,ride,wave;
uniform int page;
out vec4 color;
void main(){
    float step0=floor(ride.z+.13);
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    vec4 g=texture(paint,.51*p);
    vec4 b=texture(filament,.46*screen+.14*g.b);
    vec3 base0=texture(negative,screen*vec2(.28125,.5)+.5).rgb;
    float y=dot(base0,vec3(.2126,.7152,.0722));
    vec3 paper=lightroom(.43*screen);
    float r=length(p);
    float a=atan(p.y,p.x);
    vec3 c=base0;
    float umbra=.0;
    vec3 trans=mix(Prussian,blue,g.r);
    if(page==1){
        float d=length(p-vec2(.22,-3.82))-(3.78+.021*ride.z);
        float s=abs(d+.051*b.g);
        float inside=step(.15,s)*step(s,.28+.061*ride.z);
        if(d<-.07)c=y>.72?paper:y>.38?dusk:Prussian;
        if(d>.06)c=y>.82?paper:y>.49?blue:ink;
        if(inside>.1&&step0>0.)c=mix(c,signal,pin(p,.224));
        if(s<.09)c=step0<2.?blue:paper;
        if(s<.021)c=step0<3.?copper:Prussian;
        if(step0>2.&&d<-.38)c=base0;
    }else if(page==2){
        // Open along the face of the crystal; the socket is the next plate's moon.
        float t=(6422.-f)/5.;
        vec2 q=rot(-.28)*(screen-vec2(.23,.146))-vec2(.56,-.06);
        q+=vec2(.035,-.14)*t;
        float plane=q.y-.63*q.x+.065-.31*t+.028*(b.g-.5);
        if(plane>0.&&length(q)<.244+.07*g.r){
            c=plane<.02?ice:Prussian;
            if(plane>.028)c=core(q,c,.18,.31,.18);
        }
    }else if(page==3){
        vec2 q=p-vec2(.56,-.06);
        float sector=floor((atan(q.y,q.x)+PI)*3.8197);
        float l=length(q);
        float blade=abs(fract((atan(q.y,q.x)+PI)*3.8197)-.5);
        float tip=.41+.34*hash(sector)+.1*sin(sector*.74+ride.z);
        c=y>.84?paper:y>.53?chalk(y):Prussian;
        if(l<tip&&step0>0.){
            c=hash(sector)>.74?copper:blue;
            if(blade>.44)c=paper;
            if(l<.27+.23*g.r)c=paper;
            if(l<.23)c=Prussian;
        }
        if(l<tip&&sector<ride.z*4.7)c=base0;
        if(l<.29+.091*g.r)c=paper;
        if(l<.22+.028*g.r)c=Prussian;
        if(l<.32) c=core(q,c,.18+.041*ride.z,.31,.18);
    }else if(page==6){
        float d=length(p-vec2(.19,-.38))-(1.22+.057*ride.z);
        vec2 uv=rot(-.32)*p*vec2(.31,-.39)+.5;
        vec4 frost=texture(forest,uv);
        float charge=ss(.04,.81,ride.z*.13);
        float edge=frost.a*ss(frost.g-.12,frost.g+.06,charge);
        c=y>.69?paper:y>.43?azure:blue;
        if(d>0.)c=y>.69?china:mix(ink,blue,y);
        if(y>.76&&d<0.)c=mix(milk,pale,.14+.22*pin(screen,.31));
        if(edge>.33&&abs(uv.x-.5)<.49&&abs(uv.y-.5)<.49){
            c=d<0.?mix(milk,dusk,ss(.39,.82,frost.r)):copper;
            if(frost.r>.77&&frost.g<.43)c=signal;
        }
        if(abs(d)<.017)c=blue;
        if(abs(d+.037)<.014)c=milk;
    }else{
        float k=screen.x-.31*screen.y+.11*sin(screen.y*3.)+.22*(b.r-.53);
        float fissure=.08+.091*(ride.z-2.)+.75*ride.w;
        if(abs(k)>fissure)c=y>.71?paper:Prussian;
        else c=mix(blue,ink,y*.7);
        if(abs(k)<fissure&&y<.51)c=mix(ice,copper,y*.93);
        if(abs(abs(k)-fissure)<.018)c=signal;
    }
    color=vec4(c,1.);
}
