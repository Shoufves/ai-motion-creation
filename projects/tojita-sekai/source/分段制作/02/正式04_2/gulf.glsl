// Positive Y is down. The girl is at the world origin; the nose of her deck is x=.36.
vec3 fracture(vec3 pos,int axis,float index,float y0){
 vec2 st=axis==0?pos.zy:pos.xy;
 float height=pos.y-y0;
 vec2 bay=vec2(mod(st.x+index*4.48,6.81),height);
 vec2 slate=fold(st*.024+vec2(.251*index,.481));
 vec3 ice=texture(cliff,slate).rgb;
 vec2 tx=vec2(.022+.239*fold(vec2(st.x*.064+index*.83,0.)).x,.127+.816*fold(vec2(height*.019,0.)).x);
 vec3 color=texture(depthAtlas,tx).rgb;
 float fault=mod(bay.x,1.69);
 float bayLight=step(.913,fract(index*.593+floor(bay.x/1.69)*.693));
 float fluting=.47*box(fault,.13,.348,.009)+.17*box(fault,.382,.454,.005);
 vec3 wall=mix(vec3(.062,.16,.422),vec3(.978,.929,.896),lum(ice)*.61+.32*lum(color));
 wall=mix(wall,color,.46);
 wall*=1.-fluting*cut(1.7,2.1,height);
 wall=mix(wall,vec3(.156,.226,.503),.614*box(bay.x,4.18,5.42,.019));
 wall=mix(wall,pink,.79*bayLight*box(height,.085,1.742,.019));
 wall+=vec3(.186,.151,.131)*band(height-.116,.062,.016);
 if(axis==2)wall=mix(wall*vec3(.24,.335,.573),vec3(.019,.082,.259),.326);
 float shade=cut(2.6,2.84,st.x*.341+height-6.4*index);
 wall*=1.-vec3(.54,.431,.186)*shade;
 if(axis==1){
    vec2 cap=fold((pos.xz+index)*vec2(.158,.17));
    vec3 roof=texture(depthAtlas,vec2(.139,.071)+vec2(.129,.136)*cap).rgb;
    float joint=min(fract(pos.z*.32),fract(pos.x*.372));
    float skylight=box(cap.x,.64,.84,.004)*box(cap.y,.087,.736,.004);
    wall=mix(paper,roof,.603);
    wall=mix(wall,vec3(.34,.469,.71),skylight*.91);
    wall*=1.-.117*cut(.009,.003,joint);
    wall=mix(wall,wall*vec3(.65,.717,.847),cut(.41,.44,pos.x+.53*pos.z-index));
 }
 if(pos.x>12.&&axis!=1)wall=mix(wall,vec3(.036,.075,.332),.538);
 return wall;
}
vec3 canyonFog(vec3 c,float t,float y){
 float fog=.514*cut(4.,42.,t)+.419*cut(9.,59.,y);
 return mix(c,mix(vec3(.267,.461,.846),vec3(.072,.204,.591),cut(24.,87.,y)),fog);
}
void buildBank(inout vec3 c,vec3 o,vec3 d,inout float stop,vec3 lo,vec3 hi,float j){
 vec3 at;int side;
 if(!slab(o,d,lo,hi,stop,at,side))return;
 vec3 albedo=fracture(at,side,j,lo.y);
 if(side==1&&d.y<0.)albedo*=vec3(.132,.195,.425);
 c=canyonFog(albedo,stop,at.y);
}
void aqueduct(inout vec3 c,vec3 o,vec3 d,inout float stop,vec3 lo,vec3 hi,float j){
 vec3 hit;int face;
 if(!slab(o,d,lo,hi,stop,hit,face))return;
 float top=lo.y;
 float h=hit.y-top;
 vec3 mat=bridgePaint(hit,face,top);
 float end=hi.x-hit.x;
 float z=hit.z-lo.z;
 vec3 glaze=texture(hinge,vec2(.29,.36)+.358*(fold(hit.xz*vec2(.38,1.1))-.5)).rgb;
 if(face==1){
    if(d.y>0.){
       mat=mix(mat,vec3(.89,.917,.973)+.103*glaze,.374);
       mat*=1.-.177*band(fract(hit.x*.79)-.513,.004,.002);
       mat=mix(mat,vec3(.995,.378,.434),cut(.264,.261,end)*step(-.51,j));
       mat*=1.-vec3(.49,.41,.21)*box(hit.x-.427*hit.z,-3.91,-1.21,.026);
    }else{
       mat=mix(vec3(.081,.14,.329),glaze,.29);
       mat+=.129*band(fract(hit.x*2.46)-.43,.164,.024);
    }
 }else{
    mat=mix(mat,glaze*vec3(.265,.327,.546),.47);
    mat=mix(mat,vec3(.939,.321,.404),cut(.26,.25,end)*cut(.182,.175,h)*step(-.51,j));
    mat=mix(mat,paper,band(h-.013,.013,.003));
 }
 c=canyonFog(mat,stop,hit.y);
}
// The nose, return flange and recessed web share one red end. As the lens
// drops below the return flange, the web becomes the blue face in the next shot.
void returnNose(inout vec3 c,vec3 o,vec3 d,inout float stop,vec2 p,float detail,float size){
 vec3 pt;int face;
 float end=.168*.661;
 for(int i=0;i<2;i++){
   vec3 lo=i==0?vec3(-24.,0.,-.2024):vec3(-24.,.168,.34);
   vec3 hi=i==0?vec3(end,.168,.426):vec3(end,.782,.414);
   if(!slab(o,d,lo,hi,stop,pt,face))continue;
   float top=-pt.y/.661;
   float red=cut(-.018,-.016,pt.x/.661);
   vec3 mat=stone(p*.93,.22);
   if(face==1&&i==0){
      mat=mix(paper,vec3(.841,.847,.93),.172*(1.-detail));
      mat*=1.-(1.-detail)*(.129*band(fract(pt.x*.79)-.513,.004,.002)+vec3(.49,.41,.21)*box(pt.x-.427*pt.z,-3.91,-1.21,.026));
      mat=mix(mat,vec3(.998,.374,.481),red);
   }else if(i==0){
      top-=.019;
      mat=mix(mat,paper,band((top+.056)*size,3.,1.12));
      mat=mix(mat,paper,cut(-.019,-.016,top));
      mat=mix(mat,vec3(.998,.374,.481),red*cut(-.115,-.112,top));
   }
   c=mix(canyonFog(mat,stop,pt.y),mat,detail);
 }
}
void cantilever(inout vec3 c,vec3 o,vec3 d,inout float stop,vec2 p,float profile,float size){
 if(f>2928.){
    returnNose(c,o,d,stop,p,profile,size);
 }else{
    aqueduct(c,o,d,stop,vec3(-24.,0.,-.56),vec3(.364,.236,.56),1.);
    aqueduct(c,o,d,stop,vec3(-20.,.235,-.419),vec3(-.234,.396,.419),-1.);
 }
 vec3 at;int side;
 // The back of the cantilever runs into the same pier as its compression struts.
 buildBank(c,o,d,stop,vec3(-11.65,.227,-1.016),vec3(-7.51,98.,1.16),6.);
 buildBank(c,o,d,stop,vec3(-8.31,3.53,-.876),vec3(-6.841,5.01,.83),.22);
 if(f>2928.){
    if(slab(o,d,vec3(-8.3,.157,-.164),vec3(-.538,.284,.317),stop,at,side))
       c=stone(p*.93,.22)*mix(vec3(.812,.893,1.),vec3(1.),profile);
 }
 // Triangular haunches beneath the roadway.
 for(int i=0;i<2;i++){
   vec3 a=o-(f>2928.?vec3(-.814,.219,float(i)*.251-.041):vec3(-.684,.39,float(i)*.674-.337));
   a.xy=turn(.49)*a.xy;
   vec3 b=vec3(turn(.49)*d.xy,d.z);
   if(slab(a,b,vec3(-9.,-.098,-.089),vec3(.0,.098,.089),stop,at,side)){
      c=mix(stone(at.xz*127.,.4),paper,float(side==1)*.69);
      c*=.44+.56*cut(-7.33,-4.12,at.x);
   }
   if(slab(a,b,vec3(-7.961,-.214,-.167),vec3(-6.41,.199,.167),stop,at,side))
      c=stone(at.xz*169.,.09);
 }
}
// An outrigger over the outer return. The two load faces continue across
// the shaft; its near flank overtakes the lower bridges on the upward turn.
void cornice(inout vec3 c,vec3 ro,vec3 rd,inout float depth){
 vec3 a=ro-vec3(9.97,-7.89,-4.3);
 vec3 d=rd;
 a.xz=turn(.207)*a.xz;
 d.xz=turn(.207)*d.xz;
 a.y-=.68*a.x;
 d.y-=.68*d.x;
 vec3 hit;int face;
 for(int i=0;i<3;i++){
    vec3 lo=i==0?vec3(.0,.0,-38.):i==1?vec3(.39,.184,-38.):vec3(-.07,.981,-38.);
    vec3 hi=i==0?vec3(5.36,.231,49.):i==1?vec3(5.02,1.08,49.):vec3(5.54,1.24,49.);
    if(!slab(a,d,lo,hi,depth,hit,face))continue;
    vec2 st=face==1?hit.xz:hit.yz;
    vec3 panel=enamelWall(st,4.,face==1?.43:.86);
    vec3 ink=texture(hinge,vec2(.35,.464)+.56*(fold(st*vec2(.137,.086))-.5)).rgb;
    float lip=min(hit.x,hi.x-hit.x);
    float ribs=band(mod(hit.z+.26,2.7)-1.35,.064,.008);
    vec3 deep=print(ink,vec3(.027,.063,.198),vec3(.248,.369,.635));
    vec3 enamel=mix(deep,panel,face==1?.446:.228);
    if(i==0&&face==1){
       enamel*=1.-.31*box(lip,.297,.61,.009);
       enamel=mix(enamel,vec3(.814,.882,.992),band(lip-.072,.052,.003));
       enamel+=.132*band(lip-.264,.022,.003);
       enamel=mix(enamel,deep,.68*ribs*cut(.57,.68,lip));
       enamel*=.617+.375*cut(-1.38,-1.33,hit.z-.343*hit.x);
    }
    if(face==0)enamel=mix(enamel,pale,.747*band(hit.y-.061,.027,.004));
    c=enamel;
 }
}
vec3 gorgeView(vec2 p){
 float leap=e(2864.,2916.);
 float nearFall=e(2873.,2932.);
 float yaw=.524-.535*leap;
 float pitch=.398+1.032*leap;
 float bank=-.139-.286*leap;
 float focal=1278.-362.*nearFall;
 vec3 o=mix(vec3(-1.324,-1.42,-3.281),vec3(5.14,1.61,2.87),leap);
 o+=vec3(2.21,14.51,6.91)*e(2902.,2959.);
 // Swing round the second broken span without teleporting to the upper deck.
 float recover=e(2944.,3029.);
 float hook=e(2929.,2945.);
 float turnUp=e(2926.,2958.);
 float rise=e(2962.,3028.);
 float profile=e(2987.,3028.);
 float easeIn=r(2954.,3028.);
 float approach=easeIn*easeIn*(1.+2.*easeIn*(1.-easeIn));
 float closeUp=e(2969.,3028.);
 float feel=e(3026.,3178.);
 vec2 mark=vec2(463.+235.*feel,684.+117.*feel);
 vec2 reg=mix(vec2(789.,432.),mix(vec2(653.,519.),mark,e(2957.,3027.)),turnUp);
 pitch=mix(pitch,mix(.922,.0621,rise),turnUp)+.261*e(2924.,2938.)*(1.-e(2938.,2946.));
 bank=mix(bank,.212,turnUp)*(1.-e(2952.,3023.));
 yaw=mix(yaw,.259,turnUp)*(1.-rise);
 focal=mix(focal,1076.,turnUp);
 float si=sin(yaw),co=cos(yaw),a=sin(pitch),b=cos(pitch);
 vec3 X=vec3(co,0.,-si),Y=vec3(-si*a,b,-co*a),Z=vec3(si*b,a,co*b);
 float height=mix(42.+2.6*e(2945.,2954.),315.+267.*feel,approach);
 float span=.661*focal/height;
 // Track the lip in a long arc, then narrow the angle of view as we level out.
 float swing=e(2929.,2940.)*(1.-e(2940.,2962.));
 span=mix(span,15.88-.78*rise,rise);
 if(rise>0.)focal=height*span/.661;
 // Carry the falling lens beyond the first lip, then turn at the outer bank.
 vec3 orbit=mix(o,-Z*span,hook)+X*(11.954*swing);
 if(f>2896.&&f<2945.){
    float dt=f-2896.;
    vec3 down=o+vec3(.002*dt*dt+8.64*e(2920.,2937.),.01055*dt*dt,
                     .14*e(2904.,2914.)-9.*e(2923.,2939.));
    orbit=mix(down,orbit,vec3(e(2935.,2945.),e(2926.,2945.),e(2933.,2945.)));
    orbit.yz-=vec2(13.35,3.4)*e(2929.,2939.)*(1.-e(2939.,2945.));
 }
 o=orbit;
 vec2 scr=turn(bank)*(p-reg);
 vec3 d=Z+(X*scr.x+Y*scr.y)/focal;
 float stop=9999.;
 vec2 farUV=vec2(.489,.414)+turn(.076)*(d.xy*vec2(.321,.259)+d.xz*vec2(.062,.025))+o.xz*.002;
 vec2 wellUV=vec2(.485,.46)+d.xz*vec2(.315,-.413)+o.xz*.004;
 vec2 valley=vec2(.613+.019*feel,.483+.028*feel)+turn(-.123+.17*feel)*(p-plate*.5)/vec2(2367.+97.*feel,1431.-163.*feel);
 vec2 shear=vec2(.583,.477)+turn(-.033)*(p-plate*.5)/vec2(2367.,1401.)+o.xz*.0019;
 vec2 atlas=mix(farUV,mix(shear,valley,closeUp),turnUp);
 vec3 air=texture(organ,atlas).rgb;
 air=mix(air,print(air,vec3(.058,.21,.59),paper),.22*closeUp);
 vec3 c=mix(air,texture(depthAtlas,wellUV).rgb,cut(.32,.941,d.y+.715*hook*min(.0,o.y*.106)));
 c=mix(c,vec3(.062,.223,.642),.128*(1.-turnUp));
 // The chasm has three disconnected banks. Their distances, not a circular matte, govern visibility.
 for(int i=0;i<15;i++){
    float j=float(i);
    float depth=1.39+mod(j,5.)*9.31;
    float x=-9.53+2.8*sin(.91*j);
    float y=-3.32+mod(j,4.)*2.11;
    float h=8.3;
    if(i>=5){x=32.+6.51*sin(j*5.14);y=3.+3.53*mod(j,3.);depth-=17.21;h=13.41;}
    if(i>=10){x=2.53+14.*sin(j*8.31);y=19.+7.49*mod(j,5.);depth+=.91;h=3.68;}
    if(i==10){x=1.13;y=23.61;depth=-3.28;h=4.;}
    if(i==11){x=19.83;y=41.24;depth=7.941;}
    if(i==12){x=7.46;y=57.91;depth=-6.279;h=2.43;}
    if(i==0){x=-12.38;depth=3.23;}
    if(i==3){x=-5.06;depth=12.87;y=5.41;}
    vec3 lo=vec3(x-h*.5,y,depth-3.1);
    buildBank(c,o,d,stop,lo,lo+vec3(h,127.,6.78),j);
    buildBank(c,o,d,stop,lo+vec3(.122,-2.56,.483),lo+vec3(.51*h,.0,4.414),j+8.);
    buildBank(c,o,d,stop,lo+vec3(.122,-3.66,2.33),lo+vec3(.81,-2.56,2.96),j+8.);
 }
 // A chain of bridges, each broken at a different offset.
 for(int i=0;i<5;i++){
    float j=float(i);
    float y=6.+j*10.942;
    float gap=i==0?-1.17:i==1?3.43:i==2?7.84:i==3?5.1:11.67;
    float depth=i==0?1.28:i==1?7.79:i==2?-4.68:i==3?23.38:15.64;
    if(i==4){
      vec3 l=vec3(o.z,o.y,o.x),k=vec3(d.z,d.y,d.x);
      aqueduct(c,l,k,stop,vec3(-36.,y,depth),vec3(12.17,y+.67,depth+1.94),j);
      continue;
    }
    if(i!=2)aqueduct(c,o,d,stop,vec3(-21.,y,depth),vec3(gap,y+.47,depth+1.274),j);
    if(i==1||i==2)aqueduct(c,o,d,stop,vec3(gap+13.32,y,depth),vec3(46.,y+.67,depth+1.274),j);
    buildBank(c,o,d,stop,vec3(gap-2.49,y+.47,depth+.06),vec3(gap-1.46,101.,depth+1.2),j);
    if(i==1)buildBank(c,o,d,stop,vec3(gap-1.46,y+1.,depth+.19),vec3(gap-.74,101.,depth+.964),j);
 }
 float gust=filament(p,vec2(1480.-1922.*feel,417.+134.*sin(feel*pi)),vec2(2157.,233.),-.176);
 c=mix(c,paper,.776*gust*profile);
 // Draw toward the matching elevation. Rays become parallel on the
 // cantilever at the last inch; the city retains its own perspective.
 vec3 v=d-Z+Y*(.021*scr.x/focal)*profile;
 cantilever(c,o+profile*span*v,Z+v*(1.-profile),stop,p,profile,height);
 vec3 rel=-o;
 float z=dot(rel,Z);
 if(z>.29){
    vec2 foot=reg+turn(-bank)*vec2(dot(rel,X),dot(rel,Y))*focal/z;
    float scale=.661*focal/z;
    vec2 pos=turn(bank)*(p-foot)/scale;
    if(stop>=z-.49){
       float rim=p.x-foot.x-.168*scale;
       c=mix(c,pale,.08*band(rim,48.,52.)*profile*cut(0.,73.,foot.y-p.y));
       vec2 heel=mix(vec2(-.064,.003),vec2(-.148,.001),closeUp);
       vec2 shadow=mix(vec2(.31,.021),vec2(.318,.011),closeUp);
       c=mix(c,dark,(.621+.059*closeUp)*capsule(pos,heel,shadow));
       c=over(c,chosen(pos,.266*(1.-closeUp),mix(.253-.15*recover,.061,closeUp)));
    }
 }
 if(profile>0.){
    vec2 t=turn(.347)*(p-mark-vec2(178.,-615.)*height/956.);
    float ray=profile*cut(971.,1013.,t.x);
    c+=ray*band(t.y,4.,123.)*vec3(.277,.155,.091);
    c=mix(c,vec3(.998,.864,.772),ray*band(t.y,1.85,1.49));
 }
 // Wind streaks in planes below the platform; each stops at a distinct depth.
 for(int i=2;i>=0;i--){
   float j=float(i);
   float t=(3.46+13.316*j-o.y)/d.y;
   if(t<.01 || t>stop)continue;
   vec2 st=o.xz+t*d.xz;
   vec2 pos=turn(-.391-.481*j)*(st-vec2(4.92+2.*j-4.5*recover,2.11+3.8*j));
   vec2 tex=vec2(.64,.36)+pos*vec2(.026,.086)+vec2(f*.0021+j*.317,.032*j);
   float mist=lum(texture(mural,fold(tex)).rgb);
   float density=cut(.474,.946,mist)*band(pos.y,1.+j*.62,2.36+j*.846);
   c=mix(c,vec3(.874,.93,1.),density*(.511+.054*j)*cut(1.,8.,t)*(1.-profile));
 }
 if(f>=2929.&&f<2962.)cornice(c,o,d,stop);
 float gutter=p.x-.172*p.y;
 float beam=e(2865.,2886.)*(1.-e(2973.,3015.));
 c=mix(c,print(c,vec3(.022,.063,.211),vec3(.261,.41,.716)),beam*cut(514.,1069.,gutter)*.875);
 return c;
}
vec4 cliffLetter(vec2 p){
 float enter=e(2864.,2889.);
 float part=e(2927.,2945.);
 vec2 q=(p-vec2(999.,117.))/vec2(456.,398.);
 float plane=q.y+.029*q.x;
 float top=step(plane,.396);
 float lift=(1.-enter)*.44+part*.319;
 q.x+=lift*(1.-2.*top);
 float mask=glyph(2,q)*e(2873.,2883.)*(1.-e(2931.,2945.));
 return vec4(paper,mask);
}
