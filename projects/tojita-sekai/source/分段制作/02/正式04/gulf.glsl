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
void cantilever(inout vec3 c,vec3 o,vec3 d,inout float stop){
 aqueduct(c,o,d,stop,vec3(-24.,0.,-.56),vec3(.364,.236,.56),1.);
 aqueduct(c,o,d,stop,vec3(-20.,.235,-.419),vec3(-.234,.396,.419),-1.);
 vec3 at;int side;
 // The back of the cantilever runs into the same pier as its compression struts.
 buildBank(c,o,d,stop,vec3(-11.65,.227,-1.016),vec3(-7.51,98.,1.16),6.);
 buildBank(c,o,d,stop,vec3(-8.31,3.53,-.876),vec3(-6.841,5.01,.83),.22);
 // Triangular haunches beneath the roadway.
 for(int i=0;i<2;i++){
   vec3 a=o-vec3(-.684,.39,float(i)*.674-.337);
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
vec3 gorgeView(vec2 p){
 float leap=e(2864.,2916.);
 float nearFall=e(2873.,2932.);
 float yaw=.524-.535*leap;
 float pitch=.398+1.032*leap;
 float bank=-.139-.286*leap;
 float focal=1278.-362.*nearFall;
 vec3 o=mix(vec3(-1.324,-1.42,-3.281),vec3(5.14,1.61,2.87),leap);
 o+=vec3(2.21,14.51,6.91)*e(2902.,2959.);
 float recover=e(2944.,3029.);
 bool across=f>=2945.;
 if(across){
    pitch=.941-.501*recover;
    bank=.223-.243*recover;
    yaw=.26-.138*recover;
    focal=1102.+278.*recover;
    float span=16.21-10.22*recover;
    vec3 axis=vec3(sin(yaw)*cos(pitch),sin(pitch),cos(yaw)*cos(pitch));
    o=-axis*span;
 }
 float si=sin(yaw),co=cos(yaw),a=sin(pitch),b=cos(pitch);
 vec3 X=vec3(co,0.,-si),Y=vec3(-si*a,b,-co*a),Z=vec3(si*b,a,co*b);
 vec2 reg=across?mix(vec2(641.,516.),vec2(457.,646.),recover):vec2(789.,432.);
 vec2 scr=turn(bank)*(p-reg);
 vec3 d=Z+(X*scr.x+Y*scr.y)/focal;
 float stop=9999.;
 vec2 farUV=vec2(.489,.414)+turn(.076)*(d.xy*vec2(.321,.259)+d.xz*vec2(.062,.025))+o.xz*.002;
 vec2 wellUV=vec2(.485,.46)+d.xz*vec2(.315,-.413)+o.xz*.004;
 vec3 c=mix(texture(organ,farUV).rgb,texture(depthAtlas,wellUV).rgb,cut(.32,.941,d.y));
 vec2 shear=vec2(.583,.477)+turn(-.033)*(p-plate*.5)/vec2(2367.,1401.)+o.xz*.0019;
 if(across)c=texture(organ,shear).rgb;
 else c=mix(c,vec3(.062,.223,.642),.128);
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
 cantilever(c,o,d,stop);
 vec3 rel=-o;
 float z=dot(rel,Z);
 if(z>.29){
    vec2 foot=reg+turn(-bank)*vec2(dot(rel,X),dot(rel,Y))*focal/z;
    float scale=.661*focal/z;
    vec2 pos=turn(bank)*(p-foot)/scale;
    if(stop>=z-.49){
       c=mix(c,dark,.621*capsule(pos,vec2(-.064,.003),vec2(.31,.021)));
       c=over(c,chosen(pos,.266,.253-.15*recover));
    }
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
   c=mix(c,vec3(.874,.93,1.),density*(.511+.054*j)*cut(1.,8.,t));
 }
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
