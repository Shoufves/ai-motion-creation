if(kind==225.){
    float dt=b-color.x;
    float impulse=smoothstep(-1.68,.83,dt+.16*st.x);
    a.y-=398.*(impulse-.5);
    a.x+=color.y*139.*(impulse-.5);
    a.z+=(55.+132.*st.y)*sin(impulse*3.1416);
}else if(kind==224.){
    float phase=smoothstep(-1.16,.36,b-color.x);
    a.z+=78.*sin(phase*3.14159)*color.y;
    a.y+=54.*(1.-phase)*st.y;
}else if(kind>=230.&&kind<=234.){
    vec3 r=vec3(.9962435,.03974332,-.07693736);
    vec3 h=vec3(.08501542,-.61786148,.78167741);
    vec3 n=vec3(.01647017,.7852819,.61891928);
    vec3 mid=vec3(-865.0521,21635.7678,8966.4722);
    float j=color.x;
    float side=j<11.?-1.:1.;
    float u=st.x,v=st.y;
    float lock=smoothstep(101.4,107.8,b);
    float arm=smoothstep(103.6,109.8,b);
    float slant=-.58+.74*lock-.29*arm-.049*sin(2.14*b)*(.5-.5*lock);
    float curve=smoothstep(104.4,108.9,b)*(1.-smoothstep(111.,115.,b));
    vec3 pivot=vec3(-135.,-1390.,85.)+vec3(145.,-63.,-156.)*(1.-lock)+vec3(-122.,-541.,30.)*curve;
    float gap=b-color.y;
    float ready=smoothstep(-.69,.0,gap);
    float pluck=smoothstep(-.08,1.17,gap);
    float fall=smoothstep(1.,2.46,gap);
    float dist=1.36*(.27+.49*lock+.24*arm);
    vec3 l;
    if(kind==232.){
        float radius=(87.+color.z*19.)*v;
        l=vec3(radius*vec2(cos(u),sin(u)),-198.+color.z*29.);
        l.z+=40.*v;
        l.xy+=vec2(-713.,-3001.)*smoothstep(116.,121.,b);
    }else if(kind==234.){
        float f0=8283.52+b*(1800./205.);
        float t=clamp((f0-9338.)/82.,-.3,1.);
        float w=t*4.1;
        float big=smoothstep(9332.,9339.,f0);
        float length0=16.8+5.9*smoothstep(.03,.8,t);
        float angle=1.04+.32*w+1.27*sin(w*2.36);
        vec3 home=vec3(107.-178.*t+27.*sin(w*2.31-.95),47.-68.*t+26.*sin(w*2.7),313.-57.*t);
        float flank=1.-smoothstep(-.27,.04,t);
        home+=vec3(361.,-112.,49.)*flank;
        if(j>0.){
            float dt=(f0-9328.-j*.47)*.097;
            home=vec3(cos(j*2.4)*180.+dt*(116.+29.*j)*sign(cos(j*2.4)),75.*sin(j*5.1)+dt*(143.+82.*sin(j*2.2)),-12.-99.*dt);
            length0=29.+3.*j;
            angle+=.5*j+dt;
        }
        float roll=1.27*sin(w*3.24+j)+u*.59;
        float wing=length0*(.44+.094*u)*pow(max(0.,1.-u*u),.68);
        vec2 q=R(vec2(length0*u,wing*v*cos(roll)+length0*.22*u*u),angle);
        vec3 blade=vec3(q,v*wing*sin(roll)-.32*length0*u*u);
        a=mid+r*(home.x+blade.x)+h*(home.y+blade.y)+n*(home.z+blade.z);
        return a;
    }else{
        float uu=kind==231.?.018+.013*u:u;
        float seg=(j+uu)/22.;
        float angle=dist*(2.*seg-1.)+slant;
        float pleat=1.-abs(uu-.5)*2.;
        float radius=2185.*v;
        float bend=.082*sin(3.141593*v+seg*5.)*(1.-.83*arm);
        angle+=bend+.035*v*v;
        float z=-(102.+114.*arm)*v*pleat+v*329.*cos(angle*1.66)+v*v*176.;
        if(kind==231.)z-=53.+19.*(1.-u*u);
        vec2 paper=radius*vec2(sin(angle),cos(angle));
        l=vec3(paper,z);
        l.z-=550.*(1.-arm)*v*abs(seg-.5);
        if(kind==233.){
            float t=clamp(gap,-3.2,1.11);
            float x=side*(1400.+274.*sin(j*1.7))*(1.-v)+side*(221.+591.*sin(2.17*j))*(1.-cos(4.27*v))*v;
            float y=1275.+side*(513.-1147.*v)+939.*sin(1.75*v+1.4*j);
            float z=-3500.+158.*color.z+830.*v+389.*sin(v*4.183+j);
            float shear=smoothstep(-2.17,.47,t);
            vec3 free=vec3(x+side*310.*u*sin(3.14159*v),y+236.*u*v,z);
            l=mix(l,free,shear);
            l.z-=1711.*pluck;
            l.x+=1101.*side*pluck;
            l.y+=487.*sin(j*2.91)*pluck;
        }else{
            l.z-=ready*(32.+92.*v);
            l.xy=R(l.xy,-side*(.12*pluck+.57*fall));
            l.z-=pluck*(715.+366.*sin(j*7.)+v*886.)+1671.*fall;
            l.x+=side*(pluck*(310.+31.*cos(j*2.8))+1200.*fall);
            l.y+=pluck*(206.+223.*sin(j*8.)-v*283.)-350.*fall;
        }
    }
    vec3 disp=pivot+l;
    vec2 v1=R(disp.xz,.374);
    vec2 v2=R(vec2(disp.y,v1.y),.303);
    a=mid+r*v1.x+h*v2.x+n*v2.y;
}
