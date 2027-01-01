#version 330
//sky05
//paper
in vec2 screen;
uniform vec4 cam,ride,wave;
uniform sampler2D negative,vein;
uniform int page;
out vec4 color;
void main(){
    vec3 natural=texture(negative,vec2(.5)+screen*vec2(.28125,.5)).rgb;
    vec3 c=natural;
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    vec4 b=texture(filament,p*.27+vec2(.13,.47));
    float y=dot(natural,vec3(.21,.72,.07));
    float n=ride.z;
    vec3 paper=lightroom(p);
    if(f<6615.){
        float opening=.64-.44*wave.x+.27*wave.y;
        float lip=screen.x-.31*screen.y+.11*sin(screen.y*3.)+.22*(b.r-.53);
        if(abs(lip)>opening)c=y<.61?blue:paper;
        else if(y<.41)c=Prussian;
        if(abs(abs(lip)-opening)<.022)c=signal;
    }else if(page==8&&f<6633.){
        float t=(6633.-f)/5.;
        vec2 q=rot(-.36)*(screen-vec2(-.36,.38)+vec2(.53*t*t,.0));
        float d=q.x+.19*q.y-.11*sq(q.y)-.18*sin(.57*q.y)+.39;
        float v=ss(.55,-.12,q.y+3.15*t-1.92);
        float stroke=.046*(1.-t)*v;
        if(abs(d)<stroke+.005*v)c=milk;
        if(abs(d)<stroke)c=copper;
    }else if(page==8){
        float s=p.x+.19*p.y-.11*sq(p.y);
        float wing=sin(n*.43+.57*p.y);
        float k0=s-.18*wing;
        if(abs(k0)<1.23-.114*n)c=y>.62?milk:Prussian;
        else if(k0<.0)c=y>.65?paper:blue;
        else c=y>.64?paper:dusk;
        if(abs(k0+.39-.12*n)<.046)c=copper;
        if(abs(k0)<.09+.11*n)c=natural;
    }else if(page==9&&f<6703.){
        // The fine slipstream peels off at the right and two lips meet at the strike.
        float t=(6703.-f)/5.;
        vec2 r=screen-vec2(.21,.26)-vec2(.63,-.53)*t*t;
        vec2 q=rot(1.3-.24*t*t)*r;
        vec4 grain=texture(filament,(r+vec2(.21,.26))*.27+vec2(.073,.40));
        float left=q.x-.37*q.y*q.y+.13*grain.r-.035*t;
        float right=q.x+.36*q.y*q.y-.08*grain.b+.09*t;
        float v=ss(-.4,.04,r.x+2.36-3.21*t);
        float s=ss(-.03,.28,r.x+2.51-3.56*t);
        float line=.94*(1.-t);
        if(abs(left)<.042*line*v||abs(right)<.031*line*s)c=signal;
    }else if(page==9){
        float phi=1.3+.17*n;
        vec2 q=rot(phi)*p;
        float h=q.x-.37*q.y*q.y+.13*b.r;
        float h0=q.x+.36*q.y*q.y-.08*b.b;
        c=y>.54?milk:Prussian;
        if(h<.08&&h0>-.08)c=y>.62?blue:paper;
        if(abs(h)<.042||abs(h0)<.031)c=signal;
        if(abs(q.x)<.045*n)c=natural;
    }else{
        float u=ss(6795.,6807.,f);
        float t=p.y+.087*p.x*p.x+.12*(b.r-.47)*(1.-u);
        if(abs(t)>.94-.86*u)c=mix(Prussian,paper,ss(.27,.5,y));
        if(abs(t)<.009+.04*(1.-u))c=milk;
        if(abs(t+.053)<.011)c=blue;
    }
    color=vec4(c,1.);
}
