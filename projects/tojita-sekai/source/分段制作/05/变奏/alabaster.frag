#version 330
//sky05
//paper
in vec2 screen;
uniform vec4 cam,ride,wave;
uniform sampler2D city,forest;
uniform int page;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    vec2 q=p*vec2(.186,-.28)+vec2(.48-.00049*ride.x,.53);
    vec4 v=texture(foil,q+.04*ride.y),b=texture(filament,q+v.rg*.074);
    vec4 a=texture(paint,q*1.31+.14*b.gg);
    vec4 l=texture(city,q);
    float shade=.4*a.b+.22*b.g+.27*v.r+.21*l.g;
    vec3 paper=lightroom(p*.69);
    vec3 c=paper;
    vec2 offset=p;
    float edge0=length(offset+vec2(-.17,2.23))-(2.17+.09*ride.y);
    if(page<4){
        float axis=p.y+.24*p.x+.23*sq(p.x)+.18*(b.g-.48);
        if(page==3)axis=length(p)-.69+.18*(v.g-.42);
        c=mix(paper,chalk(.81*shade),ss(.78,.035,abs(axis)));
        if(edge0<0.&&page!=3)c=mix(glacier(shade*.81),chalk(shade+.23),ss(.26,.65,l.g));
        if(abs(edge0)<.044&&page!=3)c=ice;
        if(abs(edge0+.08)<.015&&page!=3)c=copper;
        c=mix(c,Prussian,.7*ss(.116,.01,abs(axis))*ss(.31,.65,v.g));
        if(page==2||page==3){
            float q0=length(p-vec2(.54,-.01))-.64;
            c=mix(c,blue,ss(.0,-.016,q0)*ss(.4,.97,l.r+.42*shade));
            if(abs(q0)<.021)c=milk;
        }
    }else{
        float charge=ss(6457.,6489.,f);
        vec2 point=p-vec2(.19,-.38);
        float field=length(point)-(.45+.48*charge+.057*ride.z);
        float etch=abs(p.y-.21*p.x+.32*sin(p.x*1.47)+.42*(b.r-.48));
        if(page==7){
            point=p-vec2(-.29,-2.28);
            field=length(point)-(2.17+.19*ride.y);
        }
        if(field<0.)c=mix(chalk(shade+.25),blue,ss(.59,.77,shade));
        if(field<0.&&page==6)c=mix(Prussian,glacier(shade*.74),ss(.0,.47,-field));
        if(abs(field)<.016)c=copper;
        vec2 uv=vec2(.49,.54)+rot(.19-.37*ride.y)*p*vec2(.34,-.42);
        vec4 crown=texture(forest,uv);
        if(abs(field)<.26&&crown.g<charge&&crown.a>.46)c=field<0.?milk:blue;
        if(page==7)c=mix(c,azure,.44*ss(.37,.0,etch));
        c+=vec3(.15,.37,.45)*exp(-6.*abs(field))*shade;
    }
    color=vec4(c,1.);
}
