if(f<10851.){
        vec2 gate=(uv1-vec2(.481,.7107))*sz*20.7;
        float spread=ss(10794.,10800.,f);
        float end=ss(10803.,10819.,f);
        float spring=length(vec2(gate.x,min(.0,gate.y)));
        float zone=max(spring,gate.y-.272);
        float limit=mix(1.063,.432,spread)-.33*end;
        float cover=ss(limit+.043,limit-.038,zone)*ss(10832.,10809.,f);
        vec3 mark=seal(gate);
        glaze=mix(glaze,mark,cover);
    }
