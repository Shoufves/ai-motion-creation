float s=b<beat-.013?metres1:metres;
    float head=b<beat-.013?lead1:lead;
    float gap=st.x-head;
    if(kind==1.){
        float t=max(0.,8.78048*b+.94);
        float r=1.+.19*sin(st.x*6.7+color.r)+.036*cos(st.x*26.44+color.r*3.);
        a.z-=color.r*min(120.,.4*t+1.44*t*t)*r*smoothstep(.0,.72,t-.49*abs(st.x));
        a.x+=color.x*.051*t*t;
    }else if(kind==2.){
        float d=b-.84;
        float tear=smoothstep(.12,1.81,d+.46*st.x+.04*sin(st.x*9.51));
        float r=sin(tear*1.5708);
        a.x+=color.x*(11.*tear+5.*r*st.x);
        a.z+=color.x*(36.*tear+9.*st.x*r);
        a.y+=tear*st.y*27.+r*13.*sin(st.x*3.61);
    }else if(kind==31.||kind==32.){
        float q=st.y, side=(kind==31.?-1.:1.);
        float lift=1.-smoothstep(-145.-41.*side+q*68.,-6.+65.*q,gap);
        float rebound=1.-smoothstep(-214.,-120.,gap);
        a+=color*(lift*(1.-q*.36)+lift*(1.-rebound)*.196);
        a.y+=7.*sin(lift*3.14159)*(1.-q);
        a.z+=11.*lift*side*cos(st.x*.034)*q;
    }else if(kind>=33.&&kind<=36.){
        float wing=kind==33.?-1.:1.;
        float range=clamp((head-s)*.48,14.,83.)*(1.+wing*.31);
        float t=clamp(-gap/range,0.,1.);
        float dir=.21+1.07*sin(b*.398)+.24*cos(b*.783);
        float w=sin(t*3.14159);
        float mask=pow(t,.27)*pow(1.-t,1.42)*5.7*(1.-wing*.29);
        float a0=t*.73+dir+wing*.27;
        vec3 normal=vec3(color.x,color.y,color.z);
        vec3 h=normalize(cross(normal,vec3(0.,1.,.3)));
        vec3 d=normal*cos(a0)+h*sin(a0);
        float size=smoothstep(.0,.84,b);
        float curl=wing*(11.3+3.*sin(b*1.21))*(w*.75+t*.93);
        curl+=st.y*mask;
        a+=d*curl*(.31+.69*size);
        if(b<2.4)a.xz-=vec2(9.,9.8)*(1.-smoothstep(1.23,2.4,b));
    }else if(kind>=41.&&kind<=42.){
        float x=color.x-s;
        float kick=smoothstep(.041,.2,fract(b+.07))*(1.-smoothstep(.25,.68,fract(b+.07)));
        float g=smoothstep(11.,79.,x);
        a.x+=color.y*(g*(1.6+kick*1.7)-.87*kick);
        a.z+=(.24+.83*st.x)*color.y*(2.6*g+1.1*kick);
    }else if(kind==43.||kind==44.){
        float h=1.-smoothstep(-172.,2.,color.x-head);
        a.z+=h*color.y*(15.*sin(6.*st.x+color.x))*(1.-st.y);
        a.x+=color.y*h*9.;
    }
