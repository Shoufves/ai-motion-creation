if(kind>=50.&&kind<=53.){
        float along=(st.x-color.x)/(color.y-color.x);
        float q=kind==50.?st.y:0.;
        float hit=1.-smoothstep(-316.,23.,gap);
        float pressure=exp(-abs(gap)*.013);
        float wave=sin(.00781*st.x);
        float wing=28.+65.*wave*wave;
        float reach=1.-smoothstep(.0,.61,q);
        float win=smoothstep(.06,.24,along)*(1.-smoothstep(.69,.96,along));
        {
            a.z+=reach*(hit*win*(61.+22.*sin(.0086*st.x)+wing*color.z)+16.*pressure);
            a.x+=color.z*reach*(hit*wing+pressure*21.);
            if(color.z<0.)a.z+=sin(q*4.25)*315.*win*hit;
            a.x+=hit*reach*win*color.z*108.;
            a.z-=108.*smoothstep(2130.,2646.,st.x);
            if(kind==52.)a.z+=pressure*11.;
        }
    }else if(kind>=54.&&kind<=56.){
        float t=color.x-head;
        float d=1.-smoothstep(-116.,-3.,t);
        if(kind==56.){
            float w=1.-smoothstep(-109.,183.,t-40.*st.x-11.*st.y);
            a.z+=color.y*(176.*w+48.*w*st.y);
            a.x+=color.y*(66.*w-31.*w*st.x);
            a.y+=92.*w*st.y+47.*w*st.x*color.y;
        }else{
            a.x+=color.y*d*d*(43.+71.*st.x);
            a.z+=d*(54.+88.*st.y);
        }
    }else if(kind==57.||kind==58.){
        float dist=color.x-s;
        float lift=smoothstep(16.,103.,dist);
        a.x+=color.y*lift*(56.+29.*st.x);
        a.z+=sin(color.x)*5.*lift;
    }
