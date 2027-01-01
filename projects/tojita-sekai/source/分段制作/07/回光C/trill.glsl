// The three attacks share one register. Top and bottom wings are separate
// impressions; only their home at the flower is common, not slew or depth.
        float t=f-8968.;
        float thrust=max(0.,f-8985.);
        float flight=thrust*thrust;
        float phase=smoothstep(8968.,8986.,f);
        vec2 anchor=vec2(.762-.068*phase+.0201*flight, .354+.117*phase-.013*flight);
        float size0=1.+.013*t+.009*flight;
        vec2 p=(uv-anchor)*wh/size0;
        float az=.44-.018*t+.016*flight;
        for(int j=0;j<2;j++){
            float dt=f-(j==0?8975.:8982.);
            if(dt<0.)continue;
            float growth=smoothstep(-.15,2.24,dt);
            float ang=j==0?-.721-.262*growth+.019*dt-.056*thrust:.73+.27*growth-.024*dt+.081*thrust;
            vec2 dir=vec2(cos(ang),sin(ang));
            vec2 normal=vec2(-dir.y,dir.x);
            float length0=(j==0?.372:.454)*(.726+.274*growth+.011*dt);
            vec2 at=p-dir*(.034+.001*flight);
            vec2 q=vec2(dot(at,dir),dot(at,normal))/length0;
            q.y+=(j==0?1.:-1.)*.52*q.x*(1.-q.x);
            q.y*=.91;
            vec2 st=vec2(.02,.96)+vec2(.96*q.x+.46*q.y,-.93*q.x+1.06*q.y);
            if(max(abs(st.x-.5),abs(st.y-.5))>.5)continue;
            vec3 shape=textureLod(samara,st,.65).rgb;
            if(shape.g<.5)continue;
            vec3 paper=j==0?sea:petal;
            float dark=step(0.,q.y*(j==0?1.:-1.));
            vec3 face=mix(mix(deep,paper,shape.r),mix(paper,snow,shape.r),dark);
            c=mix(j==0?ink:deep,face,smoothstep(.008,.043,shape.b));
        }
        float radius=.129+.005*smoothstep(0.,2.,t)+.009*phase;
        vec2 q=mat2(cos(az),sin(az),-sin(az),cos(az))*p/radius;
        vec2 xy=.45*q+vec2(.492,.495);
        if(max(abs(xy.x-.5),abs(xy.y-.5))<.5){
            vec3 a=textureLod(floret,xy,.87).rgb;
            if(a.g>.51){
                vec3 paper=mix(snow,sea,.28*step(.03,q.x));
                c=mix(deep,paper,a.r);
                float petalRoot=.328+.048*sin(5.*atan(q.y,q.x)+.43)+.046*(a.r-.4);
                c=mix(c,mix(mix(snow,petal,.66),deep,a.r),1.-smoothstep(petalRoot-.062,petalRoot+.041,length(q)));
                if(a.b<.039)c=deep;
                if(sqrt(abs(q.x))+.94*sqrt(abs(q.y))<.484)c=snow;
            }
        }
