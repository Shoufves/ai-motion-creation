// Coordinates shared with the trough: +y down and +z along the supply canal.
vec3 motorMetal(vec2 q,float value){
 vec3 paint=texture(hinge,vec2(.5,.4)+.53*(fold(q*vec2(.17,.33))-.5)).rgb;
 return mix(vec3(.027,.074,.262),vec3(.997,.969,.939),value)+.467*(paint-vec3(.592,.663,.832));
}
float wheelMask(vec2 hit,float turnBy,float rad,out vec3 paint){
 vec2 v=turn(turnBy)*hit/rad;
 float d=length(v),theta=atan(v.y,v.x);
 float tooth=cut(.102,.717,cos(31.*theta));
 float w=fract(theta*1.114+.5)-.5;
 float slot=abs(sin(w*.898))*d;
 float hole=min(min(.722-d,slot-.074),d-.27);
 if(hole>0.||d>.891+.075*tooth)return 0.;
 paint=motorMetal(v*5.,.871);
 float gap=fract((theta+pi)*4.9338);
 paint=mix(paint,pale,.61*band(d-.875,.032,.003));
 paint*=1.-.172*band(gap-.381,.019,.004)*step(.75,d);
 paint=mix(paint,vec3(.098,.186,.438),.854*band(d-.837,.015,.003));
 paint=mix(paint,vec3(.209,.314,.658),.89*band(d-.78,.017,.006));
 paint=mix(paint,vec3(.059,.149,.421),cut(.224,.22,d));
 paint=mix(paint,pink,band(d-.237,.015,.001));
 paint=mix(paint,paper,cut(.116,.112,d));
 paint=mix(paint,vec3(.087,.151,.378),cut(.044,.042,d));
 paint*=1.-.385*band(d-.655,.048,.006)*cut(.034,.019,slot);
 return 1.;
}
void drive(inout vec3 c,vec3 o,vec3 r,inout float stop){
 vec3 hit; int face; vec3 pat;
 for(int i=0;i<6;i++){
   float j=float(i);
   float s=i%2==0?-1.:1.;
   float z=5.6+6.71*j;
   if(z+1.5<o.z)continue;
   vec2 hub=vec2(s*(4.51+.22*sin(j*5.)),.86+1.069*cos(4.*j));
   float theta=s*(.062*(f-2144.)+1.769*j);
   float radius=3.515;
   vec2 pin=hub+vec2(cos(theta),sin(theta))*1.37;
   float t=(z-o.z)/r.z;
   if(t>.0&&t<stop){
     vec2 h=o.xy+t*r.xy-hub;
     if(wheelMask(h,-theta,radius,pat)>.5){
        c=mix(pat,pale,.61*cut(3.,29.,t));stop=t;
     }
   }
   // Follow the back of a tooth along the ray. A rim cannot disappear when viewed edge-on.
   if(t<stop&&z+.56>o.z){
      for(int k=1;k<=11;k++){
        float fraction=float(k)/11.;
        float thickness=(z+.56*fraction-o.z)/r.z;
        if(thickness<=0.||thickness>=stop)continue;
        vec2 h=o.xy+thickness*r.xy-hub;
        if(wheelMask(h,-theta,radius,pat)<.5)continue;
        float angle=atan(h.y,h.x);
        float glint=cos(1.7+angle)*.222+.59;
        vec3 metal=motorMetal(vec2(angle*4.,fraction),.164+.541*glint);
        metal*=vec3(.48,.63,.84);
        metal*=.84+.114*band(fraction-.183,.041,.005);
        c=mix(metal,pale,.5*cut(3.,29.,thickness));stop=thickness;
        break;
      }
   }
   if(slab(o,r,vec3(hub.x-.498,-35.,z+1.31),vec3(hub.x+.498,47.,z+2.18),stop,hit,face)){
       c=mix(motorMetal(hit.xy,face==0?.217:.572),pale,.5*cut(3.,25.,stop));
       c=mix(c,paper,band(abs(hit.x-hub.x)-.39,.056,.003));
   }
   // The top wrist slides vertically at fixed x; never stretch the conrod.
   float dy=sqrt(4.81*4.81-(pin.x-hub.x)*(pin.x-hub.x));
   vec2 slider=vec2(hub.x,pin.y-dy);
   float arm=(z-.169-o.z)/r.z;
   if(arm>0. && arm<stop){
      vec2 h=o.xy+r.xy*arm-pin;
      vec2 d=normalize(slider-pin);
      vec2 st=vec2(dot(h,vec2(d.y,-d.x)),dot(h,d));
      float ball=length(h);
      if(ball<.566||abs(st.x)<.254&&st.y>=0.&&st.y<4.87){
         vec3 steel=motorMetal(st,.841);
         steel=mix(steel,vec3(.93,.361,.415),.879*band(ball-.475,.087,.007));
         steel=mix(steel,motorMetal(st,.071),cut(.309,.306,ball));
         steel=mix(steel,pale,.744*band(st.x-.113,.032,.01)*step(.56,ball));
         c=mix(steel,pale,.464*cut(4.,23.,arm));stop=arm;
      }
   }
   if(slab(o,r,vec3(hub.x-.454,-26.,z-.418),vec3(hub.x+.454,slider.y+.37,z+.076),stop,hit,face)){
      float g=hit.x-hub.x;
      c=motorMetal(hit.xy,.261+.511*band(g-.166,.131,.039));
      if(hit.y< -6.7)c=motorMetal(hit.xy,.816);
      c=mix(c,pink,.89*band(hit.y+6.93,.096,.002));
      c=mix(c,pale,.5*cut(2.,21.,stop));
   }
   float fastener=(z-.481-o.z)/r.z;
   float boss=length(o.xy+r.xy*fastener-slider);
   if(fastener>.0&&fastener<stop&&boss<.464){
      c=motorMetal(slider,.822);
      c=mix(c,vec3(.068,.165,.401),cut(.343,.335,boss));
      c=mix(c,pale,band(boss-.227,.042,.009));
      c=mix(c,pale,.4*cut(3.,21.,fastener));stop=fastener;
   }
   if(slab(o,r,vec3(hub.x-.296,hub.y-.296,z+.18),vec3(hub.x+.296,hub.y+.296,z+1.41),stop,hit,face)){
      c=motorMetal(hit.zy,.201+.475*float(face==1));
   }
 }
 // Trussed crossheads bound a weaving vertical flight path.
 for(int i=0;i<4;i++){
   float j=float(i),z=2.67+10.42*j;
   float height=i==1||i==3?3.17:-3.46;
   if(slab(o,r,vec3(-9.,height-.58,z),vec3(9.,height+.58,z+1.13),stop,hit,face)){
      // Use the depth coordinate on the underside; the matte's border is transparent.
      float v=face==1?(hit.z-z)/1.13:(hit.y-height+.58)/1.16;
      vec2 paint=vec2(.216+.557*fold(vec2(hit.x/5.,0.)).x,.286+v*.419);
      vec3 art=texture(hinge,paint).rgb;
      c=face==1?vec3(.093,.16,.382)+art*vec3(.174,.222,.317):vec3(.041,.089,.257)+art*vec3(.384,.491,.635);
      c+=vec3(.144,.137,.074)*band(v-.782,.041,.007);
      c=mix(c,mix(paper,pale,.22),band(v-.907,.025,.004));
      c=mix(c,pale,.641*cut(7.,26.,stop));
   }
 }
}
vec3 flywheel(vec2 p,float z0){
 float run=r(2189.,2268.);
 float q=e(2189.,2268.);
 float swing=e(2191.,2231.);
 float roll=-.24+.51*swing-.49*e(2226.,2268.);
 float bank=sin(run*2.319*pi);
 vec3 eye=vec3(-.891*sin(2.*pi*run),1.32*cos(2.*pi*run)-.26,run*39.7-z0);
 vec2 screen=turn(roll)*(p-plate*.5);
 vec2 axis=vec2(131.*bank,-126.*sin(run*2.*pi)+116.*e(2237.,2268.));
 vec3 ray=vec3((screen-axis)/863.,1.);
 vec2 env=vec2(.519,.517)+(screen-axis)/vec2(2798.,1573.);
 vec3 c=texture(engine,env).rgb;
 c=mix(c,print(c,vec3(.021,.047,.262),pale),.367);
 float stop=9999.;
 if(f>2162.){
    // The next channel is seen all the way through the last portal.
    float z=41.-eye.z;
    vec2 g=eye.xy+z*ray.xy;
    vec2 inner=vec2(4.86,3.03);
    float edge=max(abs(g.x)-inner.x,abs(g.y)-inner.y);
    vec3 lintel=motorMetal(g,.641);
    lintel=mix(lintel,paper,band(edge-.092,.049,.006));
    lintel=mix(lintel,pink,.918*band(edge-.687,.105,.01));
    float vaneY=-3.03+6.12*e(2208.,2233.);
    float metal=max(edge,g.y-vaneY);
    lintel=mix(lintel,vec3(.125,.258,.565),.59*cut(0.,.048,g.y-vaneY)*cut(.0,-.042,edge));
    lintel=mix(lintel,pale,.641*band(g.y-vaneY,.076,.013)*cut(.0,-.042,edge));
    vec2 deep=abs(g+.84*ray.xy)-inner;
    float bevel=max(max(deep.x,deep.y),g.y+.84*ray.y-vaneY);
    vec3 well=channel(p);
    if(bevel>.0&&metal<.0){
        float t=-metal/(bevel-metal);
        float side=deep.x>deep.y?.09:.37;
        well=motorMetal(vec2(g.x+g.y,t*.78),side+.135*t);
        well+=.19*band(t-.24,.03,.007);
    }
    vec3 mouth=mix(lintel,well,cut(.027,-.017,metal));
    c=mix(c,mouth,cut(3.64,3.59,edge)*e(2162.,2176.));
 }
 drive(c,eye,ray,stop);
 float shadow=1.-cut(213.,897.,p.x);
 c*=1.-vec3(.58,.539,.331)*shadow*(1.-e(2253.,2268.));
 return c;
}
