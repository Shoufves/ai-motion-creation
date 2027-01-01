if(kind>=269.&&kind<=271.){
    float tick=8283.52+b*8.780487805;
    if(tick<9150.||tick>=9339.)return vec3(0.,-20000.,0.);
    if(kind==269.){
        float j=color.x;
        vec3 radial=vec3(st,length(st));
        float cut=smoothstep(9297.+1.68*j,9313.+1.6*j,tick);
        float collect=1.-smoothstep(9241.+3.*j,9287.,tick);
        float angle=(j+.21)*1.0471976;
        float deflect=sin(3.329*j+1.4);
        float rad=length(st);
        vec2 shift=vec2(cos(angle),sin(angle))*(cut*(632.+361.*deflect)-.18*collect*color.y);
        shift+=vec2(deflect,cos(2.14*j))*(356.*collect+cut*137.);
        float z=(160.*sin(5.*st.x)+145.*cos(4.*st.y))*collect;
        z-=cut*(163.+284.*deflect)*(rad+.14);
        return a+Kx*shift.x+Ky*shift.y+Kz*z;
    }
    float dt=tick-color.x;
    if(dt<-36.||dt>19.)return vec3(0.,-20000.,0.);
    float push=clamp(dt,-26.,12.);
    float fold=smoothstep(max(color.x-4.,9325.),max(color.x+2.,9331.),tick);
    vec3 exit0=fold*(Kx*(-247.-68.*cos(color.x))+Ky*114.*sin(color.x));
    float lift=sin(st.x*6.+color.y+dt*.23);
    if(kind==270.){
        float front=smoothstep(-7.,-.5,dt);
        float drift=18.+(color.x>9297.?37.:9.);
        return a+exit0+vec3(16.*push, -drift*push, 5.*push)
          +Ky*color.y*((front-.58)*155.+lift*75.)+Kz*lift*72.;
    }
    if(color.x>9331.5){
        // The inner four lobes leave radially. A common leftward displacement
        // would pull the lower-right lobe directly through the lens.
        vec2 radial=color.y<10.5?vec2(-.292,-.957):
                    color.y<11.5?vec2(.616,-.788):
                    color.y<12.5?vec2(-.788,.616):vec2(-.731,-.682);
        float delayed=color.y>12.5?2.44:color.y>11.5?.94:0.;
        float span=dt-delayed;
        vec3 normal=radial.x*Kx+radial.y*Ky;
        vec3 across=radial.x*Ky-radial.y*Kx;
        float reach=31.+67.*smoothstep(-2.,2.,span);
        if(color.y>10.5&&color.y<11.5)a-=Ky*93.;
        return a+normal*reach+across*(36.*sin(st.x*4.6+color.y+.216*span))
            +Kz*(delayed*34.-span*54.);
    }
    return a+exit0-Kz*push*54.+Kx*80.*sin(color.y*1.81+dt*.2)*st.x;
}
