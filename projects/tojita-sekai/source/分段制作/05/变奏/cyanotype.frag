#version 330
//sky05
//paper
in vec2 screen;
uniform vec4 cam,ride,wave,fold;
uniform sampler2D fern,bolt,city;
uniform int page;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    vec2 q=p/(1.+.027*ride.x);
    vec3 paper=lightroom(p*.37);
    vec4 g=texture(filament,.61*q+.11);
    vec4 b=texture(foil,.33*p+g.gr*.11);
    float v=.38*b.g+.42*g.r+.33*g.a;
    float r=length(p);
    float line=p.y-.18*p.x+.137*sq(p.x)-.27*(g.r-.5);
    float op=ss(.64,.08,abs(line));
    vec3 c=mix(paper,chalk(.04+.68*v),op);
    vec3 lit=mix(azure,blue,ss(-.16,.31,line));
    c=mix(c,lit,op*ss(.38,.53,v)*.59);
    c=mix(c,ice,ss(.045,.004,abs(line)));
    if(page==0){
        float radius=.47+2.94*wave.x;
        float q=r/radius;
        float seam=p.y+.61*p.x;
        vec3 cell=glacier(.36+.28*v+.19*p.y);
        cell=mix(cell,ice,ss(.85,1.,q));
        c=mix(c,cell,ss(1.,.991,q)*ss(.74,.04,wave.x)*ss(.013+2.*wave.x,.042+2.*wave.x,abs(seam)));
        float pressure=ss(5777.,5789.,f);
        c=mix(c,paper,pressure);
    }else if(page==1 || page==2){
        float leave=ss(5824.,5833.,f);
        vec2 group=rot(-.27)*(screen-vec2(1.42,-.7));
        float arc=length(group-vec2(0.,-5.3))-5.83;
        vec3 speck=mix(fog,china,ss(.18,.62,v));
        vec3 bed=mix(paper,speck,ss(.04,.0,arc)*ss(5790.,5803.,f));
        float edge=arc+.036+.072*(b.r-.3);
        if(ride.z>.21&&edge<0.){
            vec2 uv=vec2(.52+.15*group.x,.12-.51*arc);
            vec4 print0=texture(city,uv);
            float z=print0.r*.57+v*.34+.25*b.g;
            vec3 ground=z<.48?Prussian:z<.59?blue:z<.67?fog:china;
            if(abs(uv.x-.5)>.5||abs(uv.y-.5)>.49)ground=chalk(.55+.24*v);
            bed=mix(bed,ground,ss(.07,.25,-edge));
            if(edge>-.02)bed=blue;
            if(edge<-.08&&edge>-.109)bed=signal;
        }
        if(ride.z>2.18){
            vec2 uv=.5+rot(.76)*(screen-vec2(-1.43,-.82))*.46;
            vec4 fern0=texture(fern,uv);
            if(fern0.a>.47&&max(abs(uv.x-.5),abs(uv.y-.5))<.49)bed=mix(dusk,blue,fern0.r);
        }
        c=mix(bed,c,leave);
    }
    if(page>=2){
        vec2 center=vec2(2.92-1.1*wave.w,-2.41+.97*wave.w);
        vec2 u=p-center;
        float radius=2.33+1.83*wave.w+.064*ride.w;
        float d=length(u)-radius;
        float theta=atan(u.x,u.y);
        vec2 tc=vec2(theta*.74-.55*wave.w,d*.73);
        vec4 m=texture(filament,tc);
        vec4 k=texture(paint,tc+.1*m.gr);
        float fl=.28*k.r+.37*m.g+.21*m.b+.26*b.g;
        float y=d+.12*(m.g-.41)+.04*(k.a-.46);
        float inks=ss(.36,.47,fl+.09*cos(8.*y+3.*theta));
        vec3 high=chalk(fl+.25);
        vec3 bank=mix(glacier(fl-.038),high,inks);
        if(page==3){
            float slot=floor(ride.w+.2);
            float slope=length(u-vec2(-.136*slot,.05*slot))-radius;
            if(fl<.4)bank=Prussian;
            else if(slope<-.57)bank=mix(milk,blue,.36*pin(p,.32));
            else bank=china;
            if(abs(slope)<.033)bank=copper;
            if(abs(slope+.24)<.022)bank=signal;
            if(abs(y+.18)<.012)bank=milk;
        }
        if(d<.003)c=bank;
        if(abs(d)<.043)c=blue;
        if(abs(d-.018)<.013)c=milk;
        if(abs(d-.122)<.012&&fl>.53)c=signal;
        c+=vec3(.01,.12,.28)*exp(-abs(d)*9.);
    }
    if(page==1){
        vec2 h=screen-vec2(-.47,-.04);
        float phi=atan(h.y,h.x);
        float r=length(h);
        float angle=phi+.22;
        float pulse=ss(.6,5.,ride.z);
        float s=1.68+.147*sin(6.5*phi);
        if(pulse>0.&&angle<1.34*pulse&&angle>-.4&&abs(s-r)<.012)c=signal;
        if(phi>1.72&&abs(r-1.06)<.021&&phi<1.72+pulse)c=blue;
    }
    color=vec4(c,1.);
}
