if(kind==89.||kind==90.){
    float t=(st.x-head);
    float tear=1.-smoothstep(-280.,169.,t);
    float heat=1.-smoothstep(.0,319.,abs(t+79.));
    float v=st.y;
    float sign0=fract(color.x*.153)>.53?-1.:1.;
    float fold=sin(.00527*st.x+color.z);
    a+=vec3(sign0,-.47,.22+fold)*tear*(116.-v*72.);
    a+=vec3(.12,-.71,1.)*(heat*31.-23.*tear)*sign0;
    a.z+=93.*tear*fold*fold*(1.-v);
}else if(kind>=91.&&kind<=93.){
    float t=b-color.x;
    float curl=smoothstep(-.83,.38,t);
    float reach=sin(curl*3.14159);
    float gust=sin(color.x*1.814);
    a.z+=gust*(69.*curl-36.)+st.y*(38.*reach);
    a.x+=cos(color.x*1.814)*(52.*curl-26.);
    a.y-=53.*reach*(.28+st.y);
}else if(kind==94.||kind==95.){
    float t=(st.x-head);
    float hit=1.-smoothstep(-139.,22.,t);
    float rebound=exp(-abs(t+166.)*.0089);
    float forward=1.-smoothstep(90.,92.9,b);
    float person=1.-smoothstep(-75.,192.,st.x-s);
    float release=hit+.67*rebound;
    a+=color*(release+.24*person);
    a.z+=hit*(1.-st.y)*sin(.006*st.x)*73.;
    a.x+=forward*67.*rebound*st.y;
    a.y-=rebound*47.;
}
