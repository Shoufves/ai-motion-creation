vec3 pigment=mix(c,deep,outer);
    float dark=smoothstep(32.,36.,beat)*(1.-smoothstep(40.,43.,beat))+smoothstep(46.,50.,beat)*(1.-smoothstep(68.,71.,beat));
    pigment=mix(pigment,mix(deep,sky,.23),dark);
    col=vec4(pigment,1.);
