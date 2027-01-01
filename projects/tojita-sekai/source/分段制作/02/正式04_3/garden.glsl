vec3 channel(vec2 p){
 float v=clamp((f-2268.)/136.,-.39,.999);
 float curve=e(2271.,2340.);
 float dive=e(2266.,2314.);
 float rise=e(2331.,2404.);
 float roll=-.186+.315*curve-.233*rise;
 vec3 o=vec3(-1.56+4.26*curve-4.3*rise, -3.36+2.51*dive-6.38*rise,48.*v);
 vec2 q=turn(roll)*(p-plate*.5);
 vec2 axis=vec2(100.*sin(2.*pi*v),1.+126.*dive+173.*rise);
 vec3 r=vec3((q-axis)/973.,1.);

 vec2 bg=vec2(.554,.809)+vec2(r.x*.368,min(.0,r.y)*.74);
 vec3 c=texture(cascade,bg).rgb;
 float plane=-o.y/r.y;
 if(plane>0.){
   vec3 at=o+plane*r;
   float chop=sin(at.z*3.5+at.x*.141+.093*f)+noise(at.xz*vec2(.53,13.)+f*.028);
   float ripple=(.35*noise(at.xz*vec2(.639,4.)-.039*f)+.245*chop)*cut(32.,5.,plane);
   vec2 tex=vec2(.46+.285*r.x,.81+.176*cut(94.,1.,plane));
   vec3 water=texture(cascade,tex+vec2(.023,.012)*ripple).rgb;
   vec3 ref=texture(cascade,vec2(.5+.42*r.x,.804-.37*r.y)+ripple*vec2(.046,.037)).rgb;
   c=mix(water,ref,.23+.2*cut(16.,80.,plane));
   c=mix(c,vec3(.764,.907,1.),.815*cut(28.,106.,plane));
   c+=vec3(.196,.158,.105)*cut(.291,.72,ripple);
 }
 // Repeated cantilevers, with a planting bed behind the lip and a spill just outside it.
 float depth=plane>0.?plane:1.e4;
 vec3 contact;int face;
 for(int i=8;i>=0;i--){
   float j=float(i),s=i%2==0?1.:-1.;
   float z=5.4+6.37*j;
   if(z+4.6<o.z)continue;
   float w=15.+mod(5.*j,6.);
   float edge=2.12+1.55*sin(.66*j)+.097*j;
   float y=-5.04-.484*mod(j,4.)+.76*float(i==1||i==4||i==6);
   vec3 eye=vec3(o.x*s,o.y,o.z)-vec3(edge,y,z);
   vec3 view=vec3(s*r.x,r.y,1.);
   float col=w*.442;
   if(plane>0.){
      vec3 at=eye+plane*view;
      float swell=noise(vec2(at.x*.7,at.z*12.+.154*f));
      float contactZone=box(at.z,-.3,5.2,1.28)*cut(-5.,1.,at.x+swell*1.12);
      float pool=length((at.xz-vec2(-.121,1.53))*vec2(1.,.51));
      vec3 cold=mix(vec3(.102,.398,.662),vec3(.272,.73,.825),sat(swell+.34));
      float falloff=cut(70.,13.,plane);
      c=mix(c,cold,contactZone*.71*falloff);
      if(f<2327.){
         c=mix(c,paper,cut(1.55,.18,pool+swell*.45)*falloff*(.63+.32*swell));
         c+=.167*band(pool+.35*swell-1.18-.17*sin(f*.194-j),.051,.08)*falloff;
         c+=.32*cut(.859,.14,pool+swell*.81)*falloff;
      }else{
         float blend=e(2327.,2338.);
         float froth=cut(1.55,.18,pool+swell*.45)*falloff*(.63+.32*swell);
         c=mix(c,paper,froth*(1.-blend));
         c+=(1.-blend)*falloff*(.167*band(pool+.35*swell-1.18-.17*sin(f*.194-j),.051,.08)+.32*cut(.859,.14,pool+swell*.81));
         vec2 dx=at.xz-vec2(-.173,1.54);
         float lace=noise(dx*vec2(6.72,11.9)-vec2(.029*f,.08*f));
         float jump=noise(dx*vec2(9.113,41.8)+vec2(-.077*f,.01*j));
         float wake=length(vec2(dx.x+.13*dx.y,dx.y*.536))+.223*lace+.181*jump;
         float pressure=fract(.532*pool-.026*f+.21*j);
         float curl=band(pressure-.397,.024,.047)*cut(1.936,.49,wake);
         float spindrift=cut(.636,.08,wake)*(.419+.72*jump);
         float brine=cut(.86,.04,wake)*(.376+.241*lace);
         c=mix(c,mix(vec3(.561,.823,.891),paper,.698),blend*falloff*sat(brine+spindrift));
         c+=blend*falloff*max(.0,.174+.317*swell)*curl;
      }
      // Break the reflected foot on the same wave field as the outfall.
      vec3 mirror=vec3(eye.x,-2.*y-eye.y,eye.z);
      vec3 incident=vec3(view.x,-view.y,view.z);
      float jitter=swell*.31+.17*noise(at.xz*vec2(2.,17.)-.083*f);
      mirror.x+=jitter;mirror.z+=.53*jitter;
      float ref=1.e4;
      vec3 bottom;int wall;
      if(slab(mirror,incident,vec3(col-.88,.73,.75),vec3(col+.88,-y,3.78),ref,bottom,wall)){
        vec3 caustic=mix(vec3(.107,.298,.49),vec3(.771,.891,.98),float(wall==2));
        c=mix(c,caustic,sat((.51+jitter)*cut(-y-4.5,-y,bottom.y))*falloff);
      }
      float apron=max(abs(at.x-col)-.87,abs(at.z-2.25)-1.52)+jitter*.37;
      c=mix(c,vec3(.033,.275,.453),.55*cut(.54,.05,apron)*falloff);
      c=mix(c,pale,.78*band(apron-.112,.032,.087)*falloff);
   }
   // One solid slab: dark soffit, cut side, and light ceramic front.
   vec3 local; int faceId;
   if(slab(eye,view,vec3(0.,0.,0.),vec3(w,.73,4.4),depth,local,faceId)){
       float air=.797*cut(2.,51.,depth);
       vec2 st=vec2(local.x+local.z,local.y);
       vec3 pat=texture(hullMap,vec2(.165,.38)+.321*fold(st*.447)).rgb;
       vec3 rim=mix(vec3(.821,.845,.925),pat,.529);
       if(faceId==0)rim*=vec3(.578,.674,.937);
       rim=mix(rim,paper,band(local.y-.124,.083,.01));
       rim=mix(rim,pink,box(st.x,.62,1.03,.01)*box(local.y,.138,.273,.008));
       if(faceId==1){
          vec3 ribs=texture(aquifer,vec2(.186+.05*local.x,.461+local.z*.013)).rgb;
          rim=mix(vec3(.056,.141,.349),pat,.165)+ribs*.32;
          rim+=vec3(.134,.139,.191)*cut(.124,.039,abs(local.z-1.61));
          rim=mix(rim,vec3(.196,.337,.556),cut(.067,.011,local.x));
       }
       // Seepage hangs from a bed, not the screen: the streaks stay fixed to the face.
       if(faceId!=1){
          float drip=noise(st*vec2(4.,.64)+j)+.42*noise(st*vec2(18.,1.3));
          float wet=cut(.14,.37,drip)*cut(.71,.19,local.y);
          rim=mix(rim,vec3(.247,.392,.414),wet*.61);
          rim=mix(rim,vec3(.427,.534,.473),cut(.24,.389,drip)*cut(.136,.047,local.y)*.91);
          rim*=1.-.215*cut(.631,.718,local.y+drip*.146);
       }
       c=mix(rim,pale,air);
   }
   if(slab(eye,view,vec3(col-.88,.73,.75),vec3(col+.88,-y,3.78),depth,local,faceId)){
      vec3 arch=texture(aquifer,vec2(.508+.043*(local.x-col),.472+.52*(local.y-.73)/(-y-.73))).rgb;
      if(faceId==0){
          vec3 paint=texture(hullMap,vec2(.198,.11)+local.zy*vec2(.066,.106)).rgb;
          arch=mix(vec3(.104,.216,.519),paint,.482+.09*local.z);
          arch*=1.-.186*band(local.z-1.88,.156,.009);
      }
      arch*=.73+.27*cut(.67,1.7,local.y);
      float brine=local.y+y+.066*noise(local.xz*4.3+vec2(.03*f,0.));
      arch=mix(arch,vec3(.133,.431,.607),.81*cut(-.28,-.04,brine));
      arch=mix(arch,pale,band(brine+.042,.031,.032));
      float tide=noise(local.xz*5.34+vec2(j))+.41*noise(local.xy*vec2(11.8,1.1));
      float stain=cut(-1.12,-.19,local.y+y+.73*tide);
      arch=mix(arch,vec3(.31,.44,.46),stain*(.28+.45*tide));
      arch*=1.-.18*band(local.y+y+.343+.173*tide,.099,.08);
      c=mix(arch,pale,.792*cut(2.,43.,depth));
   }
   vec3 rotEye=eye-vec3(.37,.72,.0);
   vec3 rotView=view;
   rotEye.xy=turn(-.388)*rotEye.xy;rotView.xy=turn(-.388)*view.xy;
   if(slab(rotEye,rotView,vec3(.0,-.243,1.19),vec3(col*1.055,.243,2.29),depth,local,faceId)){
       vec3 enamel=texture(hullMap,vec2(.24,.273)+.268*fold(vec2(local.x,local.y+local.z)*vec2(.186,1.2))).rgb;
       vec3 strut=faceId==1?mix(vec3(.085,.162,.359),enamel,.295):mix(paper,enamel,.55);
       float joint=min(local.x,col*.89-local.x);
       strut=mix(strut,vec3(.08,.194,.463),.711*cut(.994,.344,joint));
       c=mix(strut,pale,.7*cut(3.,43.,depth));
   }
   for(int a=0;a<2;a++){
      float anchor=a==0?.39:col-.76;
      float height=.72+.408*(anchor-.37);
      if(slab(eye,view,vec3(anchor-.415,height-.43,1.026),vec3(anchor+.49,height+.484,2.39),depth,local,faceId)){
         float radius=length(local.xy-vec2(anchor,height));
         vec3 socket=mix(vec3(.092,.184,.417),vec3(.321,.463,.684),float(faceId==2));
         socket=mix(socket,pale,.92*band(radius-.266,.032,.011)*float(faceId==2));
         socket=mix(socket,vec3(.105,.208,.429),cut(.157,.147,radius));
         c=mix(socket,pale,.7*cut(3.,44.,depth));
      }
   }
   for(int k=1;k>=0;k--){
      float far=float(k);
      float t=z+.296+far*3.64-o.z;
      if(t<=0.||t>=depth)continue;
      vec2 at=eye.xy+t*view.xy;
      float x=(at.x-.11)/(w*(.72+.28*far));
      float u=mix(.043+.942*x,.989-.936*x,abs(far-mod(j,2.)));
      float v=.418+at.y/(w*(.411+.351*far));
      if(x<0.||x>1.||v>.423||v<.064)continue;
      float wind=.0029*sin(.113*f+27.*u+j)*cut(.427,.234,v);
      vec4 crown=crop(aquifer,vec2(u,v+wind));
      crown*=box(x,.032,.955,.029);
      crown.rgb=mix(crown.rgb,pale*crown.a,.812*cut(2.,44.,t)+.081*far);
      c=over(c,crown);
      if(crown.a>.56)depth=t;
   }
   // A small number of vines are rooted in the upper planting bed and hang in front of the fascia.
   if(i%3!=2){
      float t=z-.064-o.z;
      vec2 uv=eye.xy+t*view.xy;
      float span=i%3==0?6.73:8.21;
      float sway=sin(f*.107+j+uv.y)*.083*cut(.0,1.4,uv.y);
      vec2 stem=vec2(.319+(uv.x+sway-.36)/span*.476,.41+uv.y*.044);
      if(t>.0&&t<depth&&stem.x>.301&&stem.x<.812&&stem.y>.336&&stem.y<.544){
         vec4 leaf=crop(aquifer,stem);
         float green=cut(.058,.182,leaf.g-leaf.b)*cut(-.032,.045,leaf.g-leaf.r);
         leaf*=green*box(stem.y,.383,.532,.017)*box(stem.x,.326,.797,.02);
         leaf.rgb=mix(leaf.rgb,pale*leaf.a,.668*cut(2.,43.,t));
         c=over(c,leaf);
      }
   }
   // A turned-down outlet is bolted to the end cap, directly over its broken reflection.
   if(slab(eye,view,vec3(-.26,.16,.86),vec3(.18,.52,2.27),depth,local,faceId)){
      c=mix(vec3(.122,.294,.591),pale,.78*cut(1.,34.,depth)+.181*float(faceId!=1));
      c=mix(c,paper,band(local.y-.232,.044,.009));
   }
   float flow=e(2327.,2338.);
   if(f<2338.){
      float streamDepth=depth;
      if(slab(eye,view,vec3(-.216,.482,.887),vec3(-.044,-y,2.19),streamDepth,local,faceId)){
         float x=local.z+.51*local.x;
         float slide=local.y-.162*f;
         float drops=noise(vec2(x*18.,slide*.96))+.421*noise(vec2(x*68.,slide*4.36));
         float vein=fract(3.2*x+.131*sin(local.y*1.712+.079*f+x));
         float clear=.412+.487*cut(.474,.09,vein);
         vec3 water=mix(vec3(.327,.798,.941),paper,sat(.476+drops*.871));
         c=mix(c,water,sat(clear+.26*drops)*cut(57.,5.,streamDepth)*(1.-flow));
      }
   }
   // Each outlet feeds several separated, narrowing streams. Sample their axes at
   // ray depth; the phase is a time of fall, so a ripple accelerates downwards.
   if(flow>.0){
      float v2=dot(view.xz,view.xz);
      for(int k=0;k<6;k++){
         float seed=float(k)+j*.67;
         float phase=f*.122+seed;
         float start=.963+float(k)*.216+.058*sin(seed*4.827);
         vec2 axis=vec2(-.158+.052*cos(seed*2.8),start);
         float rayT=dot(axis-eye.xz,view.xz)/v2;
         if(rayT<.001||rayT>depth+.48)continue;
         vec3 near=eye+rayT*view;
         if(length(near.xz-axis)>.44)continue;
         float h=max(0.,near.y-.511);
         float clock=(sqrt(.29+1.7*h)-.538);
         float pulse=clock*5.64-phase*3.01;
         float reach=cut(.0,4.51,h);
         axis+=vec2(-.052-.035*sin(.63*phase),.036*cos(3.1*seed))*clock;
         axis+=.018*reach*vec2(sin(pulse),cos(pulse*.84));
         rayT=dot(axis-eye.xz,view.xz)/v2;
         if(rayT>depth+.028||rayT<=.001)continue;
         near=eye+view*rayT;
         float fade=box(near.y,.518,-y,.033);
         vec2 delta=(near.xz-axis)*vec2(.96,.69);
         float width=(.069+.038*sin(2.81*seed))*(1.-.397*reach);
         width*=1.+.184*sin(pulse)+.13*sin(pulse*2.21+.9*seed);
         float aa=.00087*rayT;
         float d=length(delta);
         float flowFront=cut(width+aa,width*.29-aa,d);
         float rim=band(d-.784*width,.092*width,aa+.096*width);
         float spray=noise(vec2(start*53.+2.14*seed,pulse*.97));
         float flash=sin(1.866*pulse+4.1*seed)+spray;
         vec3 tint=mix(vec3(.291,.672,.821),paper,sat(.54+.31*flash+.36*rim));
         float wet=flowFront*(.399+.37*spray+.13*flash)+.329*rim;
         c=mix(c,tint,flow*fade*sat(wet)*cut(55.,4.,rayT));
      }
   }
 }
 // Under the last flume, daylight comes through long slots between white faces.
 if(slab(o,r,vec3(-51.,-5.8,28.7),vec3(51.,-4.4,31.6),depth,contact,face)){
    vec2 xy=vec2(contact.x,contact.y+contact.z);
    vec3 coat=enamelWall(xy,2.,face==1?.67:.06);
    coat=mix(coat,paper,.782*band(contact.y+4.65,.073,.02));
    c=mix(coat,c,.97*cut(4.,12.,depth));
 }
 // During the climb, the new canopy is already visible above the waterline.
 if(f>2354.){
    // Clear the lip of the cistern. Look up through its spill and into the stacks.
    float ascent=e(2354.,2392.);
    vec2 water=q;
    water.x+=319.*ascent;
    float border=mix(-948.,1017.,ascent);
    float u=water.x*.00077+.37;
    float d=water.y-border+.078*water.x+.000093*water.x*water.x;
    if(d<1.)c=flutes(p);
    vec3 sill=enamelWall(vec2(u*4.,d*.0046),3.,.415);
    sill=mix(sill,paper,.97*box(d,-91.,-55.,1.5));
    sill=mix(sill,vec3(.167,.285,.558),box(d,4.,21.,1.5));
    sill=mix(sill,vec3(.992,.492,.516),band(d+62.,5.,1.3)*box(water.x,-401.,-278.,.5));
    c=mix(c,sill,box(d,-86.,24.,1.5));
    // The two weirs are on the near face of the moving lip. No screen-space
    // end cap: the tails fall past the bottom of the lens, never into open air.
    float show=e(2360.,2368.);
    for(int bandId=0;bandId<2;bandId++){
       float id=float(bandId);
       float origin=mix(-461.,212.,id);
       float size=mix(243.,176.,id);
       float lip=d+44.;
       float h=max(.0,lip);
       float drop=sqrt(1.+h/108.)-1.;
       float t=(f-2355.)*.178;
       float travel=drop*5.68-t;
       float widen=.964-.124*drop;
       float run=(water.x-origin-12.*drop+15.*sin(.41*t+3.*id)*drop)/size;
       float crest=box(run,-.525,.525,.012);
       vec3 trim=mix(vec3(.133,.273,.497),pale,.24);
       c=mix(c,trim,show*crest*box(lip,-5.,9.,1.17));
       c=mix(c,paper,show*crest*band(lip+4.,2.6,1.17));
       if(lip< -3.||abs(run)>.96)continue;
       float alpha=.0;
       float froth=.0;
       for(int i=0;i<9;i++){
          float index=float(i);
          float seed=1.71*index+1.239*id;
          float strength=.71+.236*sin(3.791*seed)+.134*cos(1.51*seed);
          float center=mix(-.459,.454,index*.125)+.025*sin(seed*1.061);
          center*=widen;
          float motion=travel+.271*seed;
          float waver=sin(motion*1.612+seed)*.018+sin(motion*.78+4.77*seed)*.023;
          float x=run-center-drop*(waver+.048*sin(seed+.263));
          float width=(.039+.026*sin(2.338*seed+.73))*widen*(1.+.184*sin(motion*1.43));
          float streak=noise(vec2(run*42.+3.684*seed,travel*1.55));
          float surface=noise(vec2(run*158.+.49*seed,travel*4.67));
          float gauze=cut(width*1.7+.004,.001,abs(x+.024*streak));
          float foam=band(abs(x)-width*.84,.001,.006+.17*width)*cut(-.143,.28,streak+.45*surface);
          float thread=gauze*strength*(.56+.413*streak+.367*surface);
          alpha=max(alpha,thread+.61*foam);
          froth=max(froth,foam+.264*gauze+.397*surface+.213*streak);
       }
       float air=show*cut(-2.,4.,lip)*cut(1280.,721.,h);
       float rolloff=cut(67.,3.,h)*(.39+.41*noise(vec2(run*33.,travel*2.5)));
       vec3 film=mix(vec3(.219,.569,.756),vec3(1.,.996,1.),sat(.144+froth+rolloff));
       c=mix(c,film,air*sat(alpha+crest*rolloff*.55));
       c+=paper*(show*.187*band(lip-3.,3.21,8.2)*crest*sat(.563+froth));
    }
    float spray=lum(texture(mural,vec2(.618,.573)+vec2(water.x,d)*vec2(.000215,.00024)).rgb);
    c=mix(c,vec3(.806,.937,1.),.35*band(d+63.,54.,133.)*spray);

 }
 float foam=filament(p,vec2(1742.-2177.*dive,681.+91.*dive),vec2(1420.,196.),-.091);
 c=mix(c,paper,.67*foam*e(2243.,2271.)*(1.-rise));
 float shaft=e(2258.,2264.)*(1.-e(2265.,2281.));
 c=mix(c,pale,.61*shaft*cut(771.,237.,length((p-vec2(151.,221.))*vec2(.84,1.))));
 float frost=e(2268.,2292.)*(1.-e(2355.,2388.));
 c=mix(c,vec3(.886,.955,.997),frost*.82*cut(688.,245.,length((p-vec2(1191.,311.))*vec2(.834,.87))));
 return c;
}
