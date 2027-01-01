if(kind>=71.&&kind<=74.){
    float side=kind==71.||kind==73.?-1.:1.;
    float dt=st.x-head;
    float open=1.-smoothstep(-147.-46.*side,24.+48.*side,dt);
    float front=exp(-abs(dt+85.)*.011);
    float reject=smoothstep(7570.,9660.,st.x);
    float bite=clamp(.56+.41*sin(.0161*st.x+side)+.24*sin(.028*st.x)-.12*side,.13,.95);
    float width=1.-reject*(1.-front)*bite;
    a+=color*open*width*(1.+front*.5);
    if(kind<73.)a.z+=st.y*open*side*44.*sin(.013*st.x);
    a.y+=12.*front;
}else if(kind>=75.&&kind<=77.){
    float dt=head-st.x;
    float reach=min(196.,max(73.,(head-s)*.73));
    float t=clamp(dt/reach,.0,1.);
    float side=kind==75.?-1.:1.;
    float w=sin(t*3.1415926);
    float dir=sin(.85*b)*.54+.63;
    vec3 e=normalize(color);
    vec3 alt=normalize(cross(e,vec3(.11,1.,.04)));
    vec3 norm=e*cos(dir)+alt*sin(dir);
    vec3 wing=normalize(cross(norm,vec3(.14,1.,.05)));
    float spl=sin(1.77*b);
    float lift=1.-smoothstep(60.6,63.9,b);
    float center=side*(7.2+19.*lift)*(1.-cos(3.2*t))*(.77+.23*side);
    center+=t*(11.*spl+side*(12.+9.*w));
    float turn=(.38-.2*side)*w;
    float radius=(21.-9.1*side)*(.25+.75*lift);
    float width=radius*min(1.,sqrt(t)*3.1)*(1.-t)*(.97-.41*t);
    if(kind==77.){
        width*=.78;center=0.;
    }
    vec3 axis=normalize(e+.46*norm);
    vec3 vAxis=normalize(cross(axis,vec3(.16,1.,.04)));
    vec3 liftAxis=normalize(norm*.33+wing+.13*e);
    a+=axis*(center+st.y*width)+vAxis*(side*11.*w+34.*w*lift)+liftAxis*(t*(12.+32.*lift));
    a+=vec3(0.,-11.,-8.)*sin(t*1.57);
}else if(kind==78.||kind==79.){
    float d=color.x-b;
    float side=color.y;
    float t=smoothstep(-.66,1.61,d);
    float wake=sin(t*3.1416);
    a.z+=side*((st.x-.44)*87.+16.)*wake;
    a.x+=side*((2.*t-1.)*62.+wake*26.);
    a.y+=t*53.;
}else if(kind==81.){
    float t=color.x-b;
    float toward=smoothstep(-.35,.92,t);
    float returnWave=1.-smoothstep(.14,.95,t);
    vec3 e=vec3(.31,.34,1.);
    a+=color.y*e*(toward*169.+19.);
    a.x-=127.*color.y*st.y*returnWave;
}else if(kind==82.){
    float impact=exp(-abs(b-64.)*2.55);
    float width=1.-smoothstep(63.11,64.02,b);
    float leave=smoothstep(66.04,67.71,b);
    float deflect=3.8*impact+21.*leave;
    float ripple=sin(.032*st.x+3.*b);
    a+=color*(width*(85.+ripple*9.)+deflect+546.*leave*leave);
    a.x+=leave*sign(color.z)*st.y*.62;
    a.y+=impact*11.*exp(-length(st)*.014)-107.*leave;
}
