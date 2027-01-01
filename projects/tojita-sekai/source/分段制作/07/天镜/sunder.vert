if(kind==240.||kind==241.){
    float q=st.x;
    float t=(s-q);
    float tension=smoothstep(-411.,73.,t);
    float loosen=smoothstep(-203.,182.,head-q);
    float pleat=sin(q*.0067+color.z*5.3);
    float v=clamp(st.y,.0,1.);
    a.x+=color.y*(.28+v*.72)*((tension-.3)*176.+loosen*218.);
    a.z+=sin(v*2.21+color.x)*157.*(tension+loosen)*pleat;
    a.y-=(tension-.41)*(170.+178.*v);
}else if(kind==242.||kind==243.||kind==245.){
    float dt=b-color.x;
    float fast=kind==245.?1.:.0;
    float u=st.x,v=st.y;
    float pulse=smoothstep(-1.08+.32*fast,.68-.21*fast,dt-u*.056);
    float pick=(pulse-.53);
    a.y-=(399.+173.*fast)*pick;
    a.z-=pick*(144.+111.*v)*sin(color.x*.72);
    a.x+=color.y*pick*(174.+245.*v);
}else if(kind==246.){
    float dt=b-color.x;
    float open=smoothstep(-.6,.3,dt)*(1.-smoothstep(1.4,2.7,dt));
    a.z-=open*148.*(1.-st.y);
    a.x+=sin(color.y*1.7)*open*58.;
    a.y+=open*32.*sin(st.x*3.2+color.y);
}else if(kind==244.){
    float t=clamp((b-113.54)/2.64,.0,1.);
    float u=st.x,v=st.y;
    float force=smoothstep(112.68,113.79,b);
    float blow=smoothstep(114.95,116.34,b+.28*abs(v));
    float sign0=color.x;
    a.x+=sign0*(802.*(1.-force)+1289.*blow*blow+77.*sin(3.76*u+v)*blow);
    a.y+=u*(1.-force)*660.-421.*blow;
    a.z+=sign0*(11.+182.*u)*(blow-.33);
}
