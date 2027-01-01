if(kind>=201.&&kind<=203.){
    float u=(head-st.x);
    float length0=62.+92.*smoothstep(66.,67.6,b)+64.*smoothstep(68.,78.,b)-111.*smoothstep(94.,96.3,b);
    float t=clamp(u/length0,.00001,.99999);
    float h=sign(kind-201.5);
    float v=st.y;
    float wing=smoothstep(66.,67.54,b);
    float arm=sin(t*3.14159);
    float pass=smoothstep(90.,95.7,b);
    float stability=.88+.18*sin(2.36*b);
    float scale=wing*stability*(1.23-.27*pass);
    float width=(19.-h*5.)*pow(t,.68)*pow(1.-t,2.25)*5.86*scale;
    float bow=h*scale*(50.*t+arm*(22.+13.*pass));
    vec3 other=normalize(cross(color,vec3(.0,1.,.32)));
    float shear=t*(38.+17.*sin(b*.815));
    if(kind==203.){bow=0.;width*=.096;shear*=.68;}
    a+=color*(bow+v*width)+other*(shear+arm*(12.+h*6.));
}else if(kind==211.||kind==212.||kind==213.){
    float t=b-color.x;
    float sign0=color.y;
    float open=smoothstep(-1.02,.41,t);
    float pressure=sin(open*3.14159);
    float w=kind==212.?53.:94.;
    a.y-=pressure*w*(.53+st.x*.43);
    a.z+=sign0*(st.x-.33)*w*(.98-open);
    a.x+=sign0*st.y*st.y*w*.41*open;
}else if(kind==214.||kind==215.){
    float dt=st.x-head;
    float q=1.-smoothstep(-182.,245.,dt);
    a.y-=q*32.*st.y;
    a.x+=q*45.*sin(color.x*.85);
    a.z+=47.*q*cos(.0056*st.x);
}else if(kind>=217.&&kind<=218.){
    float dist=st.x-s;
    float gone=1.-smoothstep(-87.,119.,dist);
    float curl=1.-smoothstep(-351.,-5.,st.x-head);
    float pressure=exp(-abs(st.x-head+37.)*.0043);
    a+=color*(.51*gone+.27*curl+.32*pressure);
    a.x+=pressure*57.*st.y;
    a.z+=gone*56.*sin(7.*st.y);
}else if(kind==221.||kind==222.){
    float lap=st.x-head;
    float rise=smoothstep(-220.,116.,st.x-s);
    float gleam=1.-smoothstep(-320.,240.,lap);
    a+=color*(1.-rise)*(.55+.48*gleam);
}else if(kind==220.){
    float u=b-color.x;
    float phase=smoothstep(-2.4,-.06,u+.38*st.x);
    a+=color.y*vec3(35.,-76.,37.)*(1.-phase);
}
