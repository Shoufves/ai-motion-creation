// Open the black foot of the original printed shore into a river-delta engraving.
        float pulse=ss(.22,1.47,s)*ss(.085,-.31,p.x)*ss(-.18,.185,p.y);
        vec2 p0=vec2(p.x+.63,p.y-.377);
        vec2 page=vec2(.19,.69)+rot(.77)*p0*vec2(.527,.99);
        vec3 shore=texture(Fjords,ping(page)).rgb;
        vec3 clouds=texture(Stratum,ping(page*.79)).rgb;
        vec4 port=texture(Spindle,ping(vec2(.2,.64)+rot(.7)*p0*vec2(.63,-.941)));
        float water=lum(shore);
        float curl=ss(.042,.467,lum(clouds))*(.48-water);
        float pierce=1.-pulse*ss(.53,.68,water-.15*curl)*ss(.032,.21,p.y);
        vec3 dusk=mix(vec3(.032,.082,.31),vec3(.06,.52,.89),ss(.16,.56,water));
        vec3 enamel=mix(dusk,ice,ss(.46,.62,water));
        enamel=mix(enamel,mix(port.rgb,white,.16),port.a*.79);
        float sliver=ss(.015,.0,abs(water-.61));
        base=mix(base,mix(enamel,white,sliver),pulse*ss(.884,.281,lum(base)));
