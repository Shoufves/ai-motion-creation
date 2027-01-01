#version 330
//sky05
//paper
in vec2 screen;
uniform vec4 cam,jet;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy)/cam.w;
    vec2 uv=.5+vec2(.40,-.58)*atan(p+vec2(.0,.175-.32*jet.y));
    vec3 orig=texture(base,uv).rgb;
    float air=length(p);
    vec4 s=texture(paint,p*.28+.71);
    vec3 c=mix(orig,lith(orig.g+.05,blue,azure,pale,ice),.48);
    float angle=atan(p.y,p.x);
    vec2 tc=vec2(.5)+p*vec2(.39,-.58)/(1.+.012*jet.x);
    vec4 m=texture(cloud,tc+vec2(-.026,.12));
    float hi=ss(.65,.0,air);
    c=mix(c,mix(azure,blue,.36+.26*s.r),hi*.86);
    float open=ss(5532.,5600.,f);
    vec3 sky=mix(deepPrint(p,.025*jet.x,-1.),glacier(.24+.72*s.r),ss(.73,.03,abs(p.x+.24*p.y-.25*s.b+.21)));
    float gulf=ss(.22,.0,abs(p.x-.83*p.y+.36*(s.g-.44)));
    sky=mix(lightroom(p),chalk(.04+.48*s.b),ss(.61,.04,air+.11*(s.r-.48))*.94);
    sky=mix(sky,blue,gulf*.51*ss(.75,.17,air));
    c=mix(c,sky,jet.w);
    c=mix(c,mix(lith(m.r,blue,azure,pale,ice),chalk(m.r),jet.w),m.a*ss(.19,.58,air)*.77*ss(.55,.31,abs(tc.y-.381))*(1.-.84*open));
    c+=vec3(.12,.4,.49)*exp(-air*5.);
    float gl=dot(p,vec2(.14,1.));
    c+=vec3(.42,.45,.39)*exp(-58.*abs(gl)-8.*abs(p.x));
    c=core(p,c,.097+.04*jet.y-.067*open+.106*ss(5583.,5614.,f),.095+.17*open,.18);
    if(f>=5553.){
        vec2 g=rot(-.43)*p;
        float w=abs(g.x-.011+.052*s.g);
        c+=ss(5553.,5606.,f)*exp(-28.*w)*vec3(.49,.24,.13);
    }
    color=vec4(c,1.);
}
