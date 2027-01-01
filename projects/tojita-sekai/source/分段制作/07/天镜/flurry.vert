if(kind==63.||kind==64.){
        float q=b-color.x;
        float edge=1.-smoothstep(-1.08,1.61,q);
        float relief=(1.-edge)*(.46+st.x);
        a.z+=color.y*(54.*edge+73.*relief-49.);
        a.x+=color.y*(q*.5+st.y*.4)*23.;
    }else if(kind==65.){
        float fresh=1.-smoothstep(-175.,.0,gap);
        a.z+=53.*fresh*sin(.007*st.x);
        a.x+=74.*fresh*color.y*st.y;
    }
