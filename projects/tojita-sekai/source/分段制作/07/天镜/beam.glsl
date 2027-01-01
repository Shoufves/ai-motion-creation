// Reversing the polarity of the receiving surface directly under the arc
// keeps the white fork legible on the unprinted sides of the membrane.
    if(beat>23.24 && beat<64.&&mode!=75.&&mode!=76.){
        vec3 beam=flare-org;
        float distance=length(beam);
        vec3 pole=beam/distance;
        vec3 ray=normalize(pos-org);
        float impact=length(pole-ray);
        float cut=smoothstep(23.24,25.02,beat)*(1.-smoothstep(63.3,64.,beat));
        float relief=1.-smoothstep(.028,.26,impact);
        float tint=relief*cut*(.62+.21*pat);
        c=mix(c,mix(indigo,blue,.18+.21*c.r),tint);
        if(dot(ray,pole)>.984&&length(pos-org)<distance*.87&&mode!=82.&&mode!=87.){
            if(impact<(.033+.061*pat)*cut)discard;
        }
        c+=vec3(.18,.53,.86)*cut*exp(-impact*25.);
    }
