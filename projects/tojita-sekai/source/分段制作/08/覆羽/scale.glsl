float letter(vec2 p,int k,vec2 offset,float span,float angle) {
    vec2 s=turn(-angle)*(p-offset)/span+.5;
    vec2 tile=vec2(k%8,k/8);
    vec2 q=(s+tile)*vec2(.125,.25);
    float shape=texture(folio,q).r;
    return step(0.,min(min(s.x,s.y),1.-max(s.x,s.y)))*shape;
}
vec3 first(vec3 c,vec2 p){
    if(f<9550.){
        float spill=1.-smoothstep(0.,125.,(p.x-947.)-(9547.-f)*113.);
        c=mix(c,poem(c,p),spill);
    }
    if(f<9547.||f>=9690.)return c;
    vec3 ice=vec3(.37,.96,.95);
    float hit[7]=float[7](9548.,9548.,9572.,9572.,9602.,9621.,9637.);
    float right[7]=float[7](1230.,1313.,1383.,1449.,1546.,1669.,1777.);
    float em[7]=float[7](112.,64.,98.,64.,140.,145.,77.);
    for(int j=0;j<7;j++){
        float t=f-hit[j],late=S(9661.+3.*float(j),9672.+2.4*float(j));
        float cut=1.-smoothstep(-1.,j<4?9.:3.,t);
        vec2 at=vec2(right[j]+cut*19.-late*25.,246.+(.5-float(j%2))*9.);
        if(j==4||j==5)at.y-=12.;
        if(j==6)at.y+=7.;
        float glyph=letter(p,j,at,em[j],0.);
        float edge=1.-smoothstep(t*.51+.16,t*.51+.43,(p.y-at.y)/em[j]+.39);
        if(j<4)edge=smoothstep(-.1,.37,(t+2.)*.094-(p.x-(j<2?1178.:1338.))*.004);
        c=mix(c,mix(paper,ice,.52*cut),glyph*edge*(1.-late));
    }
    return c;
}
