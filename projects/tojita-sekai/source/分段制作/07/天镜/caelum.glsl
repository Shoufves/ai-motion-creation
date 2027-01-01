if(beat>98.){
        vec3 to=vec3(.01647,.78528,.61892);
        vec3 north=vec3(.08502,-.61786,.78168);
        vec2 q=vec2(dot(ray,vec3(.99624,.03974,-.07694)),dot(ray,north));
        vec2 tex=.5+vec2(.48*q.x,-.5*q.y);
        vec3 print=texture(etch,tex).rgb;
        vec3 paper=mix(vec3(.055,.25,.717),vec3(.33,.635,.978),.64+.34*q.y);
        vec3 bright=mix(paper,vec3(.97,.979,1.),smoothstep(.23,.84,print.r));
        vec3 plate=mix(bright,print,.29);
        float face=smoothstep(99.84,105.4,beat);
        pigment=mix(pigment,plate,face);
    }
    col=vec4(pigment,1.);
