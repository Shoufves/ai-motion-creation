 // One rigid sky plane and a view-dependent water surface. The lens settles
 // onto the original dock view before the cut to the next chapter.
 float handover=e(3301.,3431.);
 float t=(f-3223.)*.041;
 float across=e(3299.,3418.);
 vec2 d=p-vec2(800.,421.);
 vec2 size=vec2(2030.-143.*breath,1141.-80.*breath);
 vec2 target=vec2(.465+(.069*breath+.018*scatter)*(1.-.287*across)+.102*across,.448);
 vec2 pitch=vec2(1.-.287*across,1.-.185*across)/size;
 float view=2397.-87.*e(3243.,3346.);
 vec2 st=mix(vec2(.455+.114*e(3217.,3401.),.448),target,handover)
             +d*mix(vec2(1.,1.777778)/view,pitch,handover);
 float dist=sat((st.y-.448)*1.98);
 vec2 k=st;
 float z=max(.048,dist);
 vec2 plane=vec2((st.x-.54)*1.82,1.)/z;
 vec2 flow=plane+vec2(.081*t,-.048*t);
 float rip=noise(flow*vec2(6.,24.));
 float wind=noise(flow*vec2(12.,83.)+vec2(-.31*t,.81*t));
 vec2 r=vec2((.0032*rip+.0018*wind),.0019*rip+.001*wind);
 r*=smoothstep(.06,.23,dist);
 r+=vec2(.0089*e(3227.,3337.)+.0066*scatter,.006*e(3220.,3346.));
 float wave=sin(387.*st.y-1.59*t+sin(st.x*14.+t))+.66*sin(162.*st.y-t+st.x*8.);
 float detail=noise(vec2(st.x*81.+t*.96,st.y*481.));
 vec2 landing=vec2(.0046*wave+.0031*detail+.0187*scatter,.0021*wave+.003*detail);
 k+=dist*mix(r,landing,e(3357.,3431.));
 k.x-=.024*breath*cut(.428,.205,st.y);
 // Continue the painted sky past the sensor corners without image-edge smearing.
 k.y=abs(k.y);
 k.x=fold(vec2(k.x,0.)).x;
