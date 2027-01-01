vec4 kana(vec2 p,float lod){
    // When the left leaf of 閉 is fixed, 世 takes the counter across the lake.
    float sway=h(8076.,8099.,F);
    float settle=h(8090.,8119.,F);
    float origin=mix(404.,248.,sway)-248.*settle;
    float scale=1.+.32*(1.-sway);
    vec2 q=p/scale+vec2(550.-origin,150.);
    vec4 color=vec4(0.);
    for(int i=0;i<6;i++){
        float t=F-on[i];
        if(t<0.)continue;
        vec2 v=q-jewels[i];
        float k=1.-h(-.45,2.8,t);
        vec2 r=q;
        if(i==0)r.x+=k*sign(v.x)*7.;
        if(i==1)r+=vec2(0.,k*(v.y*.08+7.));
        if(i==2)r.y+=12.*k;
        if(i==3)r.x+=k*mix(-9.,14.,h(595.,617.,q.x));
        if(i==4)r.y+=8.*k;
        if(i==5)r-=vec2(12.*k,0.);
        vec4 a=glyph(i,r,lod);
        float part=a.y/max(.01,a.a)*8.;
        float phase=.35*part;
        if(i==0)phase+=q.y<133.?max(.0,(132.-q.y)*.013):.009*(q.y-133.);
        if(i==1)phase+=.006*abs(q.y-68.);
        if(i==2)phase+=.006*abs(q.x-405.);
        if(i==3)phase+=min(.014*abs(v.x),.009*abs(v.y));
        if(i==4)phase+=.008*abs(q.y-36.);
        if(i==5)phase+=.008*abs(q.x-952.);
        float inked=h(-.58,.83,t+.95-phase*(i==0?1.55:1.29));
        vec4 block=paper(a,q,1.-h(.13,1.2,t-phase))*inked;
        vec2 s=q+vec2(0.,(1.-h(.0,3.5,t))*sign(v.y)*6.);
        vec4 reverse=ink(v.y<0.?foam:pink,glyph(i,s,lod).a);
        color=over(over(block,reverse*inked*(1.-h(.0,4.,t))),color);
    }
    // The three surviving strokes are shared: lintel, floor and the crossbar of 世.
    float end=1.-h(8133.,8142.,F);
    float l=h(8073.,8078.,F);
    float r=216.+287.*h(8074.,8092.,F)+197.*h(8092.,8098.,F)
              +201.*h(8098.,8109.,F)+174.*h(8111.,8122.,F);
    float reach=61.+201.*l+193.*h(8082.,8091.,F)+294.*h(8090.,8099.,F)
              +146.*h(8100.,8109.,F)+184.*h(8110.,8120.,F);
    float crease=mix(80.,121.,h(8087.,8095.,F));
    vec4 print=vec4(0.);
    float edge[5]=float[5](45.,245.,crease,56.,93.);
    float xs[5]=float[5](34.,198.,197.,664.,742.);
    float xe[5]=float[5](r,reach,min(r+54.,762.),min(r,916.),min(1017.,r+4.));
    float at[5]=float[5](8073.,8076.,8083.,8101.,8105.);
    for(int j=0;j<5;j++){
        float begin=xs[j];
        float len=xe[j];
        float age=F-at[j];
        float g=h(-.5,2.,age)*end;
        float y=edge[j];
        if(j==0)y-=12.*h(8084.,8096.,F)*h(202.,521.,q.x);
        if(j==1)y+=37.*h(8096.,8109.,F)*h(340.,641.,q.x);
        float span=h(begin-2.,begin+7.,q.x)*(1.-h(len-3.,len+2.,q.x));
        float taper=1.-h(0.,95.,abs(len-q.x));
        float strength=(j<2?.85:.47)+.15*taper;
        float rim=(1.-h(.51+taper*1.9,2.56+taper*2.1,abs(q.y-y)))*span;
        float hook=0.;
        float hand=q.y-y;
        if(j<2){
            float drop=j==0?1.:-1.;
            float lip=drop*hand;
            float point=.5+.5*sin(lip*.21+.07*F);
            float height=j==0?84.:56.;
            hook=(1.-h(.8,2.8,abs(q.x-len+lip*.014)))*h(-4.,0.,lip)*(1.-h(height-32.,height,lip));
            hook=max(hook,(1.-h(2.4,4.6,abs(q.x-len+.42*lip)))*(1.-h(4.,18.,abs(lip))));
        }
        vec3 mat=mix(glacier,snow,.34+.59*taper);
        if(j==1)mat=mix(mat,pink,.57);
        if(j==0)mat=mix(mat,foam,.37);
        g*=1.-.71*h(len+25.,len+156.,r);
        print=over(ink(mat,max(rim,hook)*strength*g),print);
        print=over(glint(vec2(q.x-len,q.y-y),vec2(19.,14.),g*.91),print);
    }
    for(int j=0;j<4;j++){
        float x=float[4](533.,601.,766.,834.)[j];
        float hit=float[4](8094.,8096.,8105.,8107.)[j];
        float peak=F-hit;
        float height=(j<2?183.:94.)*beat(peak+1.5,2.,6.5);
        float ly=j<2?121.:94.;
        float blade=(1.-h(1.,6.,abs(q.x-x)))*(1.-h(height*.1,height+.3,abs(q.y-ly)));
        print=over(ink(j%2==1?foam:snow,blade*beat(peak+1.5,2.,6.5)),print);
    }
    color=over(color,print*(1.-h(501.,582.,length(p))));
    return color;
}

vec4 ripple(vec2 p,float lod){
    vec2 q=p+vec2(539.,150.);
    float side=p.x<0.?-1.:1.;
    float go=F-8166.-abs(p.x)*.013-.93*sin(.025*p.x);
    float move=h(0.,11.,go);
    float arc=p.x/538.;
    float a=move*(.25+.45*abs(arc))*side;
    float trail=1.-h(6.,13.5,go);
    float u=p.x-(532.-min(520.,abs(p.x)))*sin(a)*.81;
    float v=p.y+move*(157.-400.*arc*arc);
    float blade=1.-h(1.,6.,go);
    vec2 r=vec2(u,v)+vec2(539.,150.);
    // Ends of the T and k hinge out into the first highlights in her hair.
    vec4 m=english(r,lod);
    float edge=(1.-h(5.,11.,go))*h(0.,4.,go);
    float line=english(vec2(r.x+side*.00078*sq(p.y)*move,119.+(r.y-119.)*(1.-.28*edge)),lod+.42).a;
    vec4 brush=ink(mix(glacier,foam,h(-250.,128.,p.x)),line*edge*.8*trail);
    float streak=exp(-sq((p.x+514.-(F-8144.)*52.+.4*p.y)/47.));
    vec4 letter=paper(m,r,streak);
    letter.rgb*=1.-streak*vec3(.57,.16,.02);
    float joint=exp(-abs(q.y-182.-.00013*sq(q.x-544.))*.64)*h(-1.,4.,go)*(1.-h(5.,12.,go));
    float fil=0.;
    for(int j=0;j<6;j++){
        float n=float(j);
        float span=h(-.5+n*.3,9.+n,go)*(1.-h(11.+n*.4,21.,go));
        float y=p.y+.14*(n-2.)*p.x;
        float x=p.x-side*(108.+62.*n+.36*y+.00063*y*y);
        fil=max(fil,(1.-h(.32,1.74,abs(x)))*(1.-h(7.,11.+313.*span,abs(y)))*span);
    }
    return over(letter*(.05*trail+.95*blade),over(brush,ink(foam,.65*max(joint,fil))));
}
