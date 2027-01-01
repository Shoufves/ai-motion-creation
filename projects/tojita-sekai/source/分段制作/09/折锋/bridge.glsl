vec3 release(vec3 position, float k) {
    float z=position.z;
    float sweep=smoothstep(351.,384.,z)*(1.-smoothstep(405.,451.,z));
    float a=smoothstep(10740.8,10746.3,f-abs(z-391.)*.11);
    float b=smoothstep(10749.,10756.,f-abs(z-404.)*.047);
    float pull=(k<10.5?1.:-1.)*sweep*(8.45*a+12.*b);
    vec3 offset=vec3(1.,k<10.5?.433:-.15,.0)*pull;
    return position+offset;
}
