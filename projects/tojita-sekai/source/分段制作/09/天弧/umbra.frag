void main(){
    vec2 p=(uv-.5)*sz;
    vec3 ray=normalize(p.x*right+p.y*down+.91*gaze);
    vec3 rim=airprint(ray);
    vec3 stars=texture(Nebula,ping(.53+rot(.32)*(.739*p+vec2(-.20,.12))*vec2(.492,.814))).rgb+night*.57;
    float edge=dot(normalize(vec3(0.,657.,-9.)-camera),ray)-.13;
    // The two horizons part; a first wake of ice stays below the lunar impression.
    vec3 c=mix(stars,rim,ss(.0,1.83,s+edge*.52*ss(0.,1.,s)));
    if(s<6.2&&ray.z>.001){
        vec2 q=(camera.xy+ray.xy*(2.745-camera.z)/ray.z)*(.91/2.745);
        q+=s*vec2(-.037,.079);
        vec3 wob=handheld(141.);
        q=rot(wob.z)*q+wob.xy;
        float u=-.421+.543*q.x;
        float e=q.y-seam(q.x);
        vec2 z=vec2(u,seam(u)+e*.67);
        vec2 far=vec2(-.421,.261)*.48+q*.78064+wob.xy*.68;
        float a;
        vec3 luna=perigee(z,far,a);
        float curve=e+ss(1.6,4.1,s)*.133*sq(q.x);
        float cut=ss(.0,-.047,curve);
        float shell=ss(2.02,1.74,abs(q.x))*ss(-1.82,-1.34,q.y);
        float slit=ss(.018,.001,abs(curve));
        float ink=ss(.0,.32,s);
        c=mix(c,luna,(1.-ink)+ink*max(a,ss(.12,-.02,curve)*.34)*shell*ss(5.71,3.26,s));
        c+=ice*.33*slit*ss(4.37,1.59,s)*ink;
    }
    pixel=vec4(c,1.);
}
