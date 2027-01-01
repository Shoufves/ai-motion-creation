if(kind>=84.&&kind<=86.){
        float t=b-color.x;
        float curl=smoothstep(-1.66,.19,t);
        float side=color.y;
        // Start to lift on the rear slope of the previous impulse.
        float shift=sin(curl*3.14159);
        a+=vec3(.17,.34,.99)*side*(76.*shift-42.*curl);
        a.x+=side*(76.*curl-19.)*(1.-st.y);
        a.y-=95.*shift*st.y;
    }else if(kind==87.){
        float t=b-color.x;
        float side=color.y;
        float lift=smoothstep(-.63,.17,t);
        a+=side*(1.-lift)*vec3(39.,4.,36.);
        a.y-=st.y*36.*lift;
    }
