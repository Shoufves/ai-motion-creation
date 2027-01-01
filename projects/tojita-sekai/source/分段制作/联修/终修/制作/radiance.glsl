vec3 corona(vec2 p,float t,float fleck){
    if(t<8260.||t>=8283.)return vec3(0.);
    float dt=t-8260.;
    float charge=.76+.24*smoothstep(0.,2.,dt);
    float breath=charge*exp(-.136*max(0.,dt-2.))*(1.-smoothstep(14.,23.,dt));
    float spread=.112+.235*(1.-exp(-dt*.33));
    vec2 q=p-vec2(.071,-.032);
    float rr=dot(q,q);
    float r=rr/(spread*spread);
    vec3 pool=vec3(.21,.51,1.)*exp(-.93*r)*(.92+.12*fleck);
    vec3 opal=vec3(.86,.87,1.)*exp(-4.8*r);
    vec3 sun=vec3(1.,.91,.79)*exp(-18.*r)*1.62;
    return breath*(pool+opal+sun+vec3(.9,.98,1.)*exp(-rr*718.)*1.56);
}
