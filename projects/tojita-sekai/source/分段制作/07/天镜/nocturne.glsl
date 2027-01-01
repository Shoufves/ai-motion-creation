if(beat>=66.){
       float s=smoothstep(66.,68.,beat);
       float open=smoothstep(70.,73.,beat)*(1.-smoothstep(79.,81.,beat));
       float skyBlue=smoothstep(86.,90.,beat)*(1.-smoothstep(101.,104.,beat));
       vec2 polarMap=.5+vec2(-.397*ray.y+.21*ray.z,-.45*ray.z);
       vec3 air=texture(skyplate,polarMap).rgb;
       vec3 cloud=texture(etch,polarMap).rgb;
       vec3 night=mix(vec3(.005,.023,.168),vec3(.027,.287,.958),.14+.49*cloud.g+.26*ray.z);
       night+=smoothstep(.57,.94,cloud.r)*vec3(.24,.38,.61)*(.63+.37*ray.z);
       vec3 field=mix(vec3(.928,.965,.999),air,.29);
       vec3 back=mix(night,field,.94*open+.43*smoothstep(82.,86.,beat)*(1.-skyBlue));
       pigment=mix(pigment,back,s);
    }
    col=vec4(pigment,1.);
