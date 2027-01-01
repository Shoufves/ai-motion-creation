// The stem end never falls into frame. Its contact point creeps towards
// the fingertips while alternating gusts catch the two lobes at different times.
vec3 flutter(vec3 c,vec2 px,float inside,vec4 wing,float bearing) {
    float t=f-9503.;
    float take=S(9544.,9550.);
    float catchup=1.-S(9546.,9552.);
    float lift=(.55*S(9502.,9507.)*(1.-S(9507.,9513.))
        +S(9515.,9523.)*(1.-S(9523.,9532.))
        +.73*S(9538.,9546.)) *catchup;
    float hook=S(9508.,9516.)*.32+S(9525.,9533.)*.31+S(9537.,9545.)*.37;
    float gust=.44+.29*sin(t*.41+.14)+.14*sin(.76*t-.58)-.106*cos(.18*t)-.069*sin(.63*t);
    gust=mix(gust,.23,S(9534.,9539.));
    gust+=.70*S(9539.,9546.);
    float oldCurl=.42*sin(.245*t)+.18*sin(.34*t+.8)+.14*sin(.108*t);
    vec2 seat=wing.xy+catchup*vec2(22.+17.*hook+1.8*sin(.7*t),9.-13.*hook-1.9*gust);
    vec2 r=px-seat;
    if(dot(r,r)>90000.) return c;
    vec2 hinge=mix(vec2(.296,.325),vec2(0.),S(9546.,9552.));
    float spin=bearing-.066+.066*oldCurl+.029*sin(.181*t);
    spin=mix(spin,2.218-.239*gust-.072*sin(t*.405+.30)+.028*sin(.95*t),catchup)-.258*lift;
    vec2 dim=wing.zw-vec2(0.,9.*oldCurl);
    dim=mix(dim,wing.zw*vec2(.979-.094*gust,1.-.13*gust),catchup);
    vec2 faceOn=turn(-spin)*r/dim+hinge;
    float w=smoothstep(.09,.79,length(faceOn-hinge));
    float wave=sin(.48*t+faceOn.x*5.-2.4*faceOn.y);
    float crest=catchup*(gust*(.66+.27*wave)+.14*sin(.54*t-.6));
    vec2 shift=mix(vec2(.4,6.3)*oldCurl*w,vec2(3.1*wave,27.*crest)*w,catchup);
    vec2 lifted=r+shift;
    vec2 direction=turn(spin)*normalize(vec2(-.66,-.744));
    vec2 transverse=vec2(-direction.y,direction.x);
    float edge=dot(lifted,transverse);
    float along=dot(lifted,direction);
    float freeEnd=smoothstep(0.,81.,along);
    float roll=lift*freeEnd;
    float width=1.-.64*roll;
    float side=(edge+roll*9.)/width;
    vec2 flatSpot=direction*(along*(1.+.04*lift))+transverse*side;
    vec2 st=turn(-spin)*flatSpot/dim+hinge;
    st.y+=(.145+.17*take)*w*st.x*st.x;
    st.y+=catchup*.089*w*wave*gust;
    vec2 sh=st-turn(-spin)*vec2(2.+w*3.+4.*crest,3.+w*(7.+3.*oldCurl+34.*crest+26.*take))/dim;
    float blur=.009+.025*w+.027*w*max(0.,crest);
    float shade=.48*sampleCut(petal,sh+.5).a;
    for(int j=0;j<6;j++) {
        vec2 v=vec2(cos(float(j)*1.0472),sin(float(j)*1.0472));
        shade+=.086*sampleCut(petal,sh+.5+blur*v).a;
    }
    c*=1.-.61*(1.-take)*shade*inside*(1.-clamp(.59*w*crest,0.,.68));
    vec2 sh2=(turn(-2.139)*(r-vec2(6.,7.+19.*lift)))/vec2(151.,119.)+hinge;
    float under=.0;
    for(int j=0;j<8;j++){
        vec2 blurPoint=vec2(cos(.7854*float(j)),sin(.7854*float(j)));
        under+=sampleCut(petal,sh2+.5+blurPoint*.044).a*.125;
    }
    c*=1.-.31*under*lift*inside*(1.-take);
    c+=vec3(.11,.013,.028)*exp(-dot(r,r)*.000114)*inside*(1.-take);
    vec4 flower=sampleCut(petal,st+.5);
    flower.rgb*=1.+.077*st.y;
    float light=smoothstep(.1,.84,sin(.13*t+st.x));
    flower.rgb+=take*flower.a*(.24*vec3(1.,.85,.78)*light*smoothstep(-.48,.16,st.y)-.19*(1.-light)*vec3(.38,.84,.61));
    flower.rgb+=catchup*flower.a*vec3(.083,.14,.10)*(crest*.67+wave*.22)*w;
    float fold=smoothstep(.08,.94,roll)*smoothstep(-18.,-7.,side);
    flower.rgb=mix(flower.rgb,vec3(1.,.79,.822)*flower.a,fold*.89);
    flower.rgb+=vec3(.0,.088,.079)*flower.a*roll*exp(-.07*abs(side+7.));
    return put(c,flower);
}

