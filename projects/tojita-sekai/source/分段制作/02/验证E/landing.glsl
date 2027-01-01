// Drive from the original world-space base of the cast shadow to the first print.
vec3 rollSnow(vec2 p){
 float roll=e(1397.,1444.);
 float k=e(1332.,1411.);
 float bearing=.043+.365*k;
 vec2 hingeAt=vec2(941.-236.*k,536.+41.*k)+turn(-bearing)*vec2(-7.,1.)*(1.097-.236*k);
 vec2 target=mix(hingeAt,vec2(361.,777.),roll);
 vec2 dir=turn(-bearing)*vec2(-562.+18.*k,242.+81.*k);
 float theta=atan(dir.y,dir.x);
 float size=mix(1.,length(dir)*(1.097-.236*k)/(.635*768.),roll);
 vec2 a=hingeAt+turn((theta-pi*1.5)*roll)*(p-target)*size;
 return plaza(a);
}

vec3 abyss(vec2 p){
 // This vanishing point is fixed to the far side of the first landing.
 float breath=e(1551.,1584.);
 float close=e(1564.,1679.);
 float scan=e(1487.,1537.);
 vec2 marker=mix(vec2(244.+949.*scan,418.),vec2(790.,444.),e(1545.,1572.))+vec2(-169.,132.)*close;
 vec2 screen=turn(-.046+.103*close)*(p-marker);
 vec2 art=vec2(.415+.092*scan+.032*close,.49+.037*breath)+turn(.063-.079*breath)*(p-plate*.5)/vec2(2490.-524.*breath,1510.-399.*breath);
 vec3 background=texture(organ,art).rgb;
 vec3 c=mix(background,print(background,vec3(.015,.064,.314),pale),.43);
 float len=96.+55.*breath+41.*close;
 float far=2120.;
 float heading=.76-.25*breath-.15*close;
 float pitch=.636-.133*close;
 float si=sin(heading),co=cos(heading),a=sin(pitch),b=cos(pitch);
 vec3 X=vec3(co,0.,-si),Y=vec3(-si*a,b,-co*a),Z=vec3(si*b,a,co*b);
 vec3 cam=-Z*far/len;
 vec3 ray=Z+(X*screen.x+Y*screen.y)/far;
 // The corner is at the origin in both views. Check vertical sides and the walkway surface.
 vec3 inv=1./ray;
 float nearest=1.e4;
 for(int i=0;i<9;i++){
   vec3 ll,ur;
   if(i==0){ll=vec3(-18.,.0,-.36);ur=vec3(.36,.33,.36);}
   if(i==1){ll=vec3(-.36,.0,-.36);ur=vec3(.36,.33,4.13);}
   if(i==2){ll=vec3(-.36,.0,3.41);ur=vec3(3.42,.33,4.13);}
   if(i==3){ll=vec3(2.7,.0,3.41);ur=vec3(3.42,.33,16.);}
   if(i==4){ll=vec3(2.7,.0,15.28);ur=vec3(14.,.33,16.);}
   if(i==5){ll=vec3(-.28,.33,-.27);ur=vec3(.26,18.,.28);}
   if(i==6){ll=vec3(2.83,.33,3.5);ur=vec3(3.31,18.,4.04);}
   if(i==7){ll=vec3(-4.45,.33,-.23);ur=vec3(-3.97,18.,.23);}
   if(i==8){ll=vec3(2.83,.33,9.48);ur=vec3(3.31,18.,9.96);}
   vec3 t0=(ll-cam)*inv,t1=(ur-cam)*inv;
   vec3 st=min(t0,t1),en=max(t0,t1);
   float t=max(st.x,max(st.y,st.z));
   if(t>min(en.x,min(en.y,en.z))||t>=nearest||t<0.)continue;
   nearest=t;
   vec3 hit=cam+t*ray;
   float dist=length(hit);
   float grain=lum(texture(cliff,fold((hit.xy+hit.zy)*.31)).rgb)-.69;
   float stripe=step(.85,fract((hit.x+hit.z)*6.));
   vec3 side=mix(vec3(.03,.06,.278),vec3(.28,.425,.75),float(t==st.x));
   side+=grain*.28+.041*stripe;
   if(i<5){
     float u=mod(i,2)==0.?hit.x:hit.z;
     float v=mod(i,2)==0.?hit.z-ll.z:hit.x-ll.x;
     float seam=band(fract(.45*u+.75)-.5,.004,.006);
     side=mix(side,pale,.76*band(hit.y-.048,.024,.006));
     if(t==st.y){
       side=vec3(.973,.979,.991)+grain*.114;
       side-=vec3(.15,.124,.056)*seam;
       side-=vec3(.19,.15,.062)*band(v-.063,.048,.007);
       float red=box(hit.x,-.03,.36,.01)*box(hit.z,-.36,.04,.01);
       side=mix(side,vec3(.986,.231,.365),red);
     }else if(max(abs(hit.x),abs(hit.z))<.37 && hit.z<.04 && hit.x>-.03)side=pink;
   }
   c=mix(side,background,.6*cut(2.,16.,dist));
 }
 // shafts of hanging wall covering the road only before it reaches the first gate
 float tide=(f-1493.);
 vec2 v=turn(-.113)*(p-vec2(1680.+10.6*(tide-38.),281.));
 float gap=abs(v.x)-147.;
 vec3 iron=texture(hinge,vec2(.04+.92*sat((v.x+147.)/294.),.12+.715*uv.y)).rgb;
 c=mix(c,iron*vec3(.25,.375,.693),cut(.7,-.7,gap));
 c=mix(c,pale,band(v.x-139.,4.,1.));
 return c;
}
