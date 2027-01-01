// Advect the line of refraction across the enclosed sea, then pass it to the iris.
    float pulse=attack.z;
    float flutter=attack.w;
    float horizon=sp(.035,.364,d)*sp(.995,.86,d);
    float wave=.147+.72*(1.-pulse);
    float front=wave-d+.027*sin(4.*a+.57*optic.x);
    float kink=bell(front/.16)*sat(pulse*2.72)*horizon;
    vec2 hitPos=rot(.186*kink)*p*(1.+.19*kink);
    vec3 echo=exposure(aperture.xy+hitPos);
    col=mix(col,echo,.73*kink*(1.-sheet*.58));
    col=mix(col,mix(snow,dye,.21),thread(front,.007)*kink);
    float pressure=.84*pulse+.67*flutter;
    float knuckle=sp(.25,.06,abs(d-1.08));
    vec3 enamel=tint(.22+.72*col.r+.17*col.g,ink,indigo,dye,mist);
    col=mix(col,enamel,pressure*knuckle*.87);
    col=mix(col,snow,pressure*(thread(d-1.031,.007)+thread(d-1.063,.003)));
    col=star(p,col,sat(.8*pulse+.51*flutter),.218+.13*pulse);
    color=vec4(col,1.);
