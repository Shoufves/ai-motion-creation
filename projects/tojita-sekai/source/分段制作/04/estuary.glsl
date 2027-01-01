uniform vec4 tip;
uniform float side;
float riseAlong(float x,float k){
    float s=x*.028+.048*tip.z+1.84*k;
    return .72+.28*sin(s)+.22*sin(.38*s-.042*tip.z);
}
vec3 edged(vec3 p){
    float k=p.z<0.?-1.:1.;
    float d=abs(p.z);
    float off=11.+6.*tip.w;
    if(d<off)return p;
    float width=72.+29.*tip.w;
    float lateral=riseAlong(p.x,k);
    float curl=(k<0.?tip.y:tip.x)*lateral;
    float arc=clamp(curl,.003,1.92);
    float portion=clamp((d-off)/width,.0,1.);
    float excess=max(0.,d-width-off);
    float theta=portion*arc;
    float tangent=sin(theta),vertical=cos(theta);
    float q=width/arc;
    float y=q*(1.-vertical);
    float outZ=off+q*tangent;
    float normalHeight=p.y;
    float rim=1.-ramp(0.,55.,excess);
    y+=vertical*normalHeight+min(27.,excess)*tangent*(.68+.32*rim);
    outZ+=excess*mix(1.,max(.11,vertical),rim)-tangent*normalHeight;
    float sweep=sin(.066*p.x-.52*k+.029*tip.z);
    float shift=portion*portion*(4.+5.*sweep)*arc;
    return vec3(p.x+shift,y,k*outZ);
}
