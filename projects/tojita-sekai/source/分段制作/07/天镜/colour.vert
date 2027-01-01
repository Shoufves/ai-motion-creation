if(kind==61.||kind==62.){
        float t=color.x-b;
        float q=clamp(1.-t,-1.,1.27);
        vec3 ax=b<beat-.013?fw1:fw;
        vec3 off=xyz-(b<beat-.013?org1:org);
        vec3 b0=dot(ax,off)*ax;
        vec3 r=off-b0;
        float a0=sign(sin(1.73*color.x+.16))*(q*.86+.5*q*q*q)*(.78+.41*st.x);
        float swell=smoothstep(-.12,1.,q);
        float fold=smoothstep(-.91,.0,-t+.19);
        float spread=1.-.46*smoothstep(.9,1.76,t)+.78*swell;
        a+=-r+spread*(r*cos(a0)+sin(a0)*cross(ax,r));
        a+=ax*(1.-fold*10.)*(.72+.55*st.x);
    }
