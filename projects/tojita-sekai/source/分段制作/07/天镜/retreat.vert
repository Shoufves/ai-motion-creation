if(kind==247.){
    float f0=8283.52+b*1800./205.;
    float t=f0-color.x, sg=color.y;
    vec3 tx=vec3(.99624,.03974,-.07694);
    vec3 ty=vec3(.08502,-.61786,.78168);
    vec3 tn=vec3(.01647,.78528,.61892);
    float lap=smoothstep(-2.,4.8,t-.66*st.y);
    float shift=smoothstep(-.6,6.1,t+.57*st.y);
    float u=st.x,v=st.y;
    float rot=lap*1.67+.19*sin(3.3*v+4.*u)*lap;
    float span=394.+22.*color.z;
    float hinge=(color.z>1.5?.45:.21)*(1.-lap);
    a+=tx*sg*(span*(u*(cos(rot)-1.)+1.26*shift)+74.*(1.-smoothstep(-12.,-.5,t))+hinge*span);
    a+=ty*sg*span*(u*.27*lap-.17*shift+.29*hinge);
    a+=tn*span*(u*sin(rot)*.63-.36*shift);
}else if(kind==248.){
    float f0=8283.52+b*1800./205.;
    float dt=f0-color.x;
    vec3 tn=vec3(.01647,.78528,.61892);
    float pulse=smoothstep(-4.9,3.6,dt-.49*st.x);
    float far=smoothstep(9300.,9335.,color.x);
    float release=smoothstep(9331.,9337.,f0);
    a-=tn*((pulse-.5)*(419.+475.*far)+release*256.);
}
