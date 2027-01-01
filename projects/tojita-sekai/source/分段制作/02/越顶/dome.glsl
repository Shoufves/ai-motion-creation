// One side of the vault becomes the other as the view goes past the pole.
        vec2 polar=vec2(.5)+vec2(ray.x,ray.y)*vec2(.684,.652);
        vec3 overhead=texture(diffuse,clamp(polar,.001,.999)).rgb;
        overhead=mix(overhead,vec3(.78,.85,1.),.39);
        float top=(1.-smoothstep(.33,.83,ray.y))*smoothstep(138.,158.,frame);
        float edge=1.-smoothstep(.83,.98,abs(ray.x));
        sky=mix(sky,overhead,top*edge);
