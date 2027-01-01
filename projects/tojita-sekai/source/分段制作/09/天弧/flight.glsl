uniform sampler2D Spindle,Lilt,Sail;
vec4 botany(vec2 uv0,int k){
    vec2 t=vec2[4](vec2(351,335),vec2(1006,350),vec2(347,928),vec2(973,922))[k];
    vec2 span=vec2[4](vec2(656,572),vec2(360,567),vec2(620,210),vec2(462,444))[k];
    if(any(greaterThan(abs(uv0),.5*span/max(span.x,span.y))))return vec4(0.);
    return texture(Lilt,(uv0*max(span.x,span.y)+t)/1254.);
}
vec4 spinning(vec2 p,float a,float pitch,int k){
    vec2 u=rot(-a)*p;
    float h=1.+u.x*.38*sin(pitch);
    u.y=(u.y+.18*(.95-4.*u.x*u.x)*sin(pitch))/(.17+.83*abs(cos(pitch)));
    vec4 v=botany(u/h,k);
    v.rgb=mix(v.rgb,v.rgb*vec3(.58,.65,.97),.47-.47*cos(pitch));
    return v;
}
vec3 flight(vec3 c,vec2 p,float d,float drift,float roll){
    for(int i=0;i<16;i++){
        float h=float(15-i),a=hash(vec2(h,12.9)),b=hash(vec2(h,17.5));
        float z=d-(.83+h*.467+.61*a);
        if(z<.06)continue;
        float s=(i%2==0?1.:-1.);
        vec2 x=rot(roll)*(vec2(s*(.41+.35*b),.31-a*.62)+vec2(drift*(.1+b*.46),.18*sin(h+z*.61)));
        float wide=.06+.152*pow(a,3.);
        vec2 r=(p*z-x-vec2(.19*sin(d*.81)-.07,-.098)*z)/wide;
        c=over(c,spinning(r,1.3*h-d*(.26+a*.3),z*(1.1+a)+h,(i%3)+1)*ss(.03,.13,z));
    }
    return c;
}
