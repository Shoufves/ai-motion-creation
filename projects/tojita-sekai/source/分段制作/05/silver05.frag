#version 330
//sky05
in vec2 screen;
uniform vec4 ride,cam,wave;
uniform int page;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    float sky=ride.y;
    vec2 tc=rot(.21)*p/(1.+sky*.45)*vec2(.17,.248)+vec2(.47,.24-.0006*ride.x);
    vec4 a=texture(filament,tc),g=texture(paint,tc*1.47);
    float k=.52*a.g+.33*a.a+.13*g.b+.18*g.r;
    float h=p.y-.057*p.x+.124*sq(p.x)-.28*(a.b-.49);
    vec3 c=deepPrint(p,.1*ride.x,.17);
    float r=length(p);
    if(page==0){
        float band=h-.072*cos(4.*p.x+sky)-.13*(g.g-.5);
        vec3 gas=mix(orchid(.22+.79*k),glacier(k*1.14),ss(-.63,.53,p.x));
        c=mix(c,gas,ss(.59,.03,abs(band))*ss(.12,.75,k));
        c+=vec3(.23,.51,.73)*exp(-6.2*abs(band))*k;
        c=mix(c,ice,ss(.012,.0,abs(band))*ss(.49,.88,k));
        float radius=.47+3.41*wave.x;
        float d=r/radius;
        float i=dot(p,vec2(.53,.72))/radius;
        vec3 cold=glacier(.18+.33*k+.11*i);
        vec3 limb=lith(.44*k+.22*d+.36,blue,leaf,pale,ice);
        vec3 shade=mix(cold,limb,ss(.81,.95,d-.27*i+.28*(k-.48)));
        c=mix(c,shade,ss(1.007,.994,d)*ss(.71,.11,wave.x));
    }else{
        // Opaque marbled cyclones on the foreshortened disk; the rift becomes its blue limb.
        vec2 pivot=vec2(-.84+.71*sky,-2.7-2.4*sky);
        vec2 q=p-pivot;
        float radius=2.61+2.54*sky;
        float d=(length(q)-radius);
        float theta=atan(q.x,q.y);
        vec2 uv=vec2(theta*.49-.14*sky,d*.91);
        vec4 t=texture(filament,uv*.67);
        float stripe=.17*(t.r-.47)+.074*(t.g-.42);
        vec4 brush=texture(foil,vec2(uv.x*3.,uv.y+stripe));
        float w=.49*brush.g+.38*brush.r+.43*t.g;
        float sheets=cos(11.*(d+1.21*stripe+.16*t.b)+3.1*theta)+.92*(t.g-.5);
        vec3 lower=mix(glacier(w*.79),orchid(.58*w+.25),ss(-.09,.21,sheets+.66*d));
        lower=mix(lower,ice,ss(.61,.86,w+.43*d));
        c=mix(c,lower,ss(.0,-.023,d));
        c+=vec3(.26,.79,.72)*exp(-10.*abs(d));
        c+=vec3(.59,.36,.42)*exp(-4.9*abs(d-.01))*ss(.8,.0,abs(p.x));
    }
    c+=vec3(.64,.93,1.)*exp(-6.33*r);
    color=vec4(c,1.);
}
