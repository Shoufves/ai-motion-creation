// The same unpremultiplied paint is lit from the four sets in both shots.
uniform sampler2D bounce;
#ifdef CUTS
uniform sampler2D gobo;
#endif
vec4 gloved(vec2 screen,vec2 local,vec3 background) {
    // Sub-pixel breathing keeps the first-person arm alive without changing
    // the registered hand position or finger silhouette.
    local += vec2(.42*sin(f*.055),.24*cos(f*.047));
    vec2 uv0=(local-vec2(-192,480))/vec2(896,768);
    vec4 tex=sampleCut(mitt,uv0);
    if(tex.a<.001)return vec4(0.);
    vec3 v=tex.rgb/max(tex.a,.01);
    vec3 haze=texture(bounce,uv).rgb;
    vec3 lamp=texture(bounce,uv+vec2(.103,-.057)).rgb;
    float ridge=v.b;
    float ink0=v.r;
    float n=v.g;
    float lux=dot(lamp,vec3(.3,.57,.13));
    float k=clamp(.071+.53*ink0+.38*n+.18*ridge,0.,1.);
    vec3 base=vec3(11,17,51);
    vec3 dye=vec3(43,60,114);
    vec3 clear=vec3(113,154,216);
    vec3 c;
#ifdef CUTS
    if(f>=9399.&&f<9432.) {
        float drift=sin(local.x*.017+local.y*.023+f*.17);
        vec3 snow=texture(bounce,uv+vec2(-.033,.132)).rgb;
        base=vec3(19,32,62);
        dye=vec3(65,104,152);
        clear=vec3(182,220,255);
        k+=.056*drift+.084*lux-.049;
        c=mix(base,dye,k)+(.54*n+.19*ink0)*snow*vec3(51,59,74);
        c+=vec3(2.3,3.1,4.4)*drift*n;
    } else if(f>=9432.&&f<9469.) {
        float sun=smoothstep(.41,.991,texture(gobo,uv).g);
        float treeSweep=.5+.5*sin(screen.x*.008+screen.y*.003-f*.045);
        base=vec3(31,32,62);
        dye=vec3(77,78,117);
        clear=vec3(211,195,158);
        c=mix(base,dye,k)+vec3(91,76,55)*(.54*n+.31*ink0+.29)*sun;
        c+=vec3(18,13,25)*treeSweep*(.15+.22*n);
        c+=vec3(12,16,27)*n*(1.-sun);
        ridge*=.24+.58*sun;
    } else if(f>=9469.&&f<9503.) {
        base=vec3(36,27,58);
        dye=vec3(102,84,126);
        clear=vec3(255,221,179);
        vec2 d=(screen-vec2(531,657))/vec2(153.,109.);
        float gold=exp(-dot(d,d));
        c=mix(base,dye,k)+vec3(32,22,14)*gold*n+vec3(29,24,21)*lux*(.46*n+.47*k);
        c+=vec3(42,24,12)*haze*(.08+.24*n)*smoothstep(.12,.85,lux);
        c+=vec3(25,12,9)*exp(-dot((screen-vec2(515,715))/vec2(250.,180.),vec2(1.)))*.18*n;
        c+=vec3(9,8,5)*haze*ink0;
    } else
#endif
    {
        c=mix(base,dye,k)+vec3(18,28,44)*n*(.54+lux);
        c+=vec3(7,13,29)*ink0*haze;
        if(f>=9503.) {
            vec2 d=(local-vec2(391,749))/vec2(111.,62.);
            c+=vec3(32,4,12)*exp(-dot(d,d))*(1.-S(9545.,9550.));
        }
    }
    c=mix(c,clear,clamp(ridge*.79,0.,.82))*(1./255.);
    c=mix(c,background,.16*(1.-tex.a));
    c+=.077*haze*ridge;
    return tex.a*vec4(c,1.);
}

