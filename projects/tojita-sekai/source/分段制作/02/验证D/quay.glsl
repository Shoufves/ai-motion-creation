uniform vec4 optics;
uniform vec2 lifted,rolls;
vec3 ice(vec2 q){
 float m=lum(texture(terrace,fold(q*vec2(.00068,.002)+vec2(.5,.86))).rgb);
 float cloud=lum(texture(mural,fold(q*vec2(.00075,.0015)+vec2(.54,.21))).rgb);
 float v=.565+.258*cloud+.104*noise(q*.061)+.21*noise(q*.016)+.083*m;
 return mix(vec3(.669,.736,.886),paper,v);
}
vec3 deckEnd(vec2 xy){
 float x=xy.x,y=xy.y;
 vec2 q=vec2(x+522.,y)*vec2(.00062,.00112);
 float t=lum(texture(cliff,fold(q+vec2(.22,.17))).rgb);
 vec3 wall=mix(vec3(.022,.058,.207),vec3(.236,.319,.508),t);
 float bands=mod(156.+x,275.);
 wall=mix(wall,wall*.41,cut(61.,57.,bands));
 wall+=vec3(.067,.063,.09)*noise(xy*.023);
 wall+=.041*noise(xy*.075);
 wall=mix(wall,vec3(.083,.102,.248),.56*cut(20.,171.,y));
 float chip=x+109.+.44*y+20.*noise(xy*.018);
 float edge=.113*max(0.,x+251.)+14.*noise(xy*.035)+3.*noise(xy*.212);
 vec3 chalk=mix(pale,ice(xy),cut(-.114,.49,noise(xy*.011)));
 wall=mix(wall,mix(pink,wall,.21*noise(xy*.053)+.18),cut(1.,4.,chip)*cut(187.,114.,y));
 return mix(wall,chalk,cut(edge+6.,edge-6.,y));
}
vec3 quay(vec2 p){
 // Inverse projection against the snow, the cut ends and the lower service deck.
 
 float pan=e(1493.,1550.);
 float pitch=.1+.081*e(1494.,1534.)-.019*e(1549.,1580.);
 float sn=sin(optics.w),cs=cos(optics.w),a=sin(pitch),b=cos(pitch);
 vec3 X=vec3(cs,0.,-sn),Y=vec3(-sn*a,b,-cs*a),Z=vec3(sn*b,a,cs*b);
 vec2 lens=(p-optics.xy)/optics.z;
 vec3 cam=-Z*8.6;
 vec3 ray=Z+(X*lens.x+Y*lens.y)/8.6;
 vec2 st=p/plate;
 vec2 uv0=vec2(.652-.125*pan-.172*e(1541.,1585.),.421+.246*pan)+vec2(.82,.566)*(st-.5);
 vec4 distant=texture(terrace,clamp(uv0,.0,1.));
 vec3 sky=pigment(uv0);
 vec3 deep=mix(distant.rgb,sky,distant.a);
 vec3 fog=texture(bowl,fold(vec2(.283+.096*pan-.132*e(1538.,1585.),.025)+st*.62)).rgb;
 float padding=cut(.595,.806,uv0.y)+.23*pan;
 vec3 c=mix(deep,mix(fog,paper,.15),sat(padding));
 float shade=st.x-.235*st.y+.012*pan-.14*e(1546.,1583.);
 float sunward=cut(.354,.66,shade);
 c=mix(c,vec3(.153,.253,.509),.521*(1.-sunward)*cut(.732,.29,st.y));
 vec3 lit=mix(paper,mix(fog,paper,.43),cut(.031,.504,st.y));
 c=mix(c,lit,sunward*.921);
 c=mix(c,vec3(.232,.37,.643),cut(.145,.48,st.y)*cut(.68,.375,st.y)*.39);
 float gust=brush(turn(.171)*(p-vec2(-987.+(f-1493.)*48.,647.-130.*pan)),vec2(1557.,164.),32.,-84.);
 c=mix(c,paper,gust);
 float t=(-cam.y+.109)/ray.y;
 vec3 road=cam+t*ray;
 float rail=road.z-.163*(road.x-.613);
 float s=road.x;
 float depth=1000.;
 if(t>0. && s>.386 && abs(rail)<.67){
    vec2 pt=vec2(s,rail)*409.;
    vec3 slab=ice(pt);
    slab=mix(slab,vec3(.441,.521,.755),.63*cut(.35,.01,rail+.67));
    float seam=mod(s+.124,2.33);
    float stripe=cut(.05,.01,seam);
    slab=mix(slab,vec3(.35,.46,.64),stripe*.78);
    slab=mix(slab,vec3(.606,.683,.816),.31*cut(.53,.82,rail));
    slab=mix(slab,stone(pt,.47),.45*cut(1.41,.57,s+.34*rail));
    slab=mix(slab,vec3(.438,.527,.761),.62*cut(1.51,.65,s-.22*rail));
    c=mix(slab,c,.91*cut(4.,12.,s));
    depth=t;
 }
 float front=(-.67-.163*.613-cam.z+.163*cam.x)/(ray.z-.163*ray.x);
 vec3 ob=cam+front*ray;
 if(front>0. && front<depth && ob.x>.393 && ob.y>.109){
    vec2 xy=vec2(ob.x,(ob.y-.109));
    vec3 side=stone(xy*455.,.057);
    float rib=mod(ob.x+.124,2.33);
    vec3 jacket=texture(hinge,vec2(.041+.897*rib/2.33,.15+.69*clamp(xy.y/.674,0.,1.))).rgb;
    float thickness=.54+.169*cut(.2,.0,abs(rib-.345));
    if(xy.y<thickness || rib<.34){
        side=mix(side,vec3(.224,.326,.65)*jacket,.86*cut(.04,.052,xy.y));
        side=mix(side,pale,cut(.038,.025,xy.y+.017*noise(xy*89.)));
        c=mix(side,c,.85*cut(3.2,13.,ob.x));
        depth=front;
    }
 }
 float snow=-cam.y/ray.y;
 vec3 floor=cam+snow*ray;
 float ds=floor.z;
 float notch=ds<-.215?.529:(ds>.136?.443:.613);
 if(snow>0. && snow<depth && floor.x<notch && ds>-.67 && ds<.54){
    vec2 point=floor.xz*395.;
    vec3 surface=ice(point);
    float v=floor.x-.082+.399*ds+.006*noise(point*.093);
    float sun=band(v,.673,.032)*box(ds,-.596,.628,.157);
    surface=mix(surface,vec3(.497,.603,.827),.61*band(v,.873,.317));
    surface+=vec3(.239,.231,.212)*sun;
    surface+=vec3(.027,.023,.026)*noise(point*.033);
    surface=mix(surface,pale,.38*cut(.32,.5,-ds));
    c=surface;
    depth=snow;
 }
 for(int i=0;i<3;i++){
   float edge=i==0?.529:(i==1?.613:.443);
   float u=(edge-cam.x)/ray.x;
   vec3 end=cam+u*ray;
   bool lip=i==0?(end.z<-.215 && end.z>-.67):(i==1?(end.z>=-.215 && end.z<.136):(end.z>=.136 && end.z<.54));
   if(u>0. && u<depth && end.y>.0 && lip){
     vec3 tip=deckEnd(vec2(-181.+end.z*147.,end.y*657.));
     c=mix(tip,vec3(.575,.664,.927),.21);
     depth=u;
   }
 }
 // The two corner returns, with real thickness and contact over the lower landing.
 for(int i=0;i<2;i++){
   float lipZ=i==0?-.215:.136;
   float root=(lipZ-cam.z)/ray.z;
   vec3 face=cam+ray*root;
   if(root>0. && root<depth && face.y>0. && face.y<1.21 &&
      face.x<.613 && face.x>=(i==0?.529:.443)){
     c=stone(face.xy*630.,.32);
     c=mix(c,pale,cut(.046,.007,face.y));
     depth=root;
   }
 }
 float face=(-.67-cam.z)/ray.z;
 vec3 hit=cam+face*ray;
 if(face>0. && face<depth && hit.y>=0. && hit.x<=.529){
    vec2 a=vec2(hit.x-.529,hit.y)*624.;
    float taper=hit.x+.45*hit.y+.031*noise(a*.065);
    if(taper<.76)c=deckEnd(a);
 }
 // The long drop shadow turns away from the viewer as we come down to deck level.
 vec2 spot=mix(feet.zw,feet.xy,cut(-.017,.017,lifted.y-lifted.x));
 vec2 g=(p-spot)/seat.z;
 vec4 ghost=crop(actor,(vec2(g.x+g.y*5.4,-g.y*6.8)*700.+vec2(512.,831.))/1024.);
 c=mix(c,vec3(.163,.248,.528),.31*ghost.a*cut(.189,.119,g.y)*cut(-.002,.013,g.y)*cut(-.026,.019,g.x+.84));
 for(int i=0;i<2;i++){
    vec2 tip=i==0?feet.xy:feet.zw;
    float air=lifted[i];
    // The cast shadow remains soft in flight. Only the ball or heel
    // that actually bears weight contributes a narrow contact.
    vec2 soil=(p-tip)/seat.z-vec2(0.,air);
    float heelAir=air+.078*sin(rolls[i]);
    vec2 os=(soil-vec2(-.042,.005))/vec2(.078+.22*air,.013+.24*air);
    float ambient=exp(-dot(os,os))*cut(.161,.0,air);
    vec2 under=(soil-vec2(-.008,.0008))/vec2(.023,.0042);
    vec2 aft=(soil-vec2(-.079,.0008))/vec2(.012,.0039);
    float toe=exp(-dot(under,under))*cut(.008,.0002,air);
    float heel=exp(-dot(aft,aft))*cut(.006,.0,heelAir);
    c=mix(c,vec3(.102,.146,.309),.213*ambient+.446*max(toe,heel));
 }
 vec2 src=(p-seat.xy)*700./seat.z;
 vec4 art=crop(actor,(src+vec2(512.,831.))/1024.);
 vec3 col=art.rgb/max(.001,art.a);
 float hi=lum(col);
 col=mix(col,mix(vec3(.056,.088,.239),vec3(.974,.967,1.),hi),.297);
 col=mix(col,vec3(.159,.269,.538),.174*cut(-329.,-46.,src.y));
 col=mix(col,vec3(.98,.917,.86),.048*cut(-339.,-588.,src.y)*cut(1514.,1495.,f));
 c=mix(c,col,art.a);
 float skate=brush(turn(.081)*(p-vec2(592.+(f-1493.)*39.,675.-46.*pan)),vec2(833.,131.),-14.,-8.);
 c=mix(c,vec3(.957,.982,1.),skate*.731);
 return c;
}
vec3 scene(vec2 p){
 if(f<1259.)return apertureD(p);
 if(f<1330.)return abutment(p);
 if(f<1414.)return plaza(p);
 if(f<1493.)return portrait(p);
 return quay(p);
}
