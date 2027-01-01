// This is also the first shape of the exit. Its ground shear resolves as the camera banks.
 vec2 v=vec2(-562.+18.*sail,242.+81.*sail);
 vec2 normal=normalize(vec2(-v.y,v.x));
 vec2 z=inverse(mat2(normal*length(v)*mix(.63,1.,e(1382.,1439.)),v))*(q-vec2(-7.,1.));
 vec4 body=cel(vec2(240.,787.)+z*vec2(768.,-768.),0);
 vec3 ink=mix(vec3(.061,.127,.36),vec3(.27,.38,.634),.45*blue+.16*noise(q*.023));
 float attach=capsule(q,vec2(-6.,2.),vec2(43.,22.));
 ink=mix(ink,vec3(.07,.135,.334),e(1420.,1437.));
 c=mix(c,ink,max(attach*(1.-e(1428.,1440.)),mix(.91,1.,e(1422.,1438.))*body.a)*cut(8.,-23.,lip));
