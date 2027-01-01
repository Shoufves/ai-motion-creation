float run=smoothstep(66.18,67.24,beat);
    vec2 q=.5+vec2(.427*ray.x+.14*ray.y,-.46*ray.z);
    vec3 skyline=texture(skyplate,q).rgb;
    vec3 zone=mix(vec3(.029,.099,.61),sky,.37+.51*sky.r);
    float flare=1.-smoothstep(71.,73.,beat)+smoothstep(78.,82.,beat)*(1.-smoothstep(85.,87.,beat))+smoothstep(91.,94.,beat)*(1.-smoothstep(96.,101.,beat));
    vec3 flash=mix(vec3(.016,.051,.164),zone,.23+.74*cirrus.r);
    pigment=mix(pigment,mix(mix(skyline,vec3(.986,.986,.997),.76),flash,flare),run);
    col=vec4(pigment,1.);
