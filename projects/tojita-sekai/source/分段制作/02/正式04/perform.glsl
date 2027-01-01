// All cels share the same 809 high negative. Do not pose joints between prints.
vec4 cel(vec2 p,int i){
 float x0=i==0?0.:(i==1?469.:1165.);
 float x1=i==0?462.:(i==1?1161.:1941.);
 if(i==0){
   p.x=250.+(p.x-250.)*1.061;
   float tide=sin(.107*f+.015*p.x-.012*p.y);
   float rise=e(1448.,1487.);
   float lash=cut(233.,105.,p.x);
   if(f>=1397. && p.y<392.){
     float lift=e(1410.,1440.);
     float tip=e(1453.,1480.);
     float gust=mix(tip,e(1461.,1480.),e(1471.,1480.))-.49*e(1480.,1496.);
     float delay=(f-1460.)*.205-.015*(224.-p.x);
     float angle=mix(-.963+.393*lift+.823*gust,-.47+.723*gust,e(1479.,1491.))+.10*sin(delay);
     float free=mix(cut(230.,84.,p.x-.416*max(0.,p.y-140.)),cut(206.,61.,p.x),e(1455.,1479.));
     float yBend=free*(17.*sin(delay*.8+p.y*.028)+13.*sin(.037*p.y+delay));
     vec2 local=p-vec2(239.,101.);
     vec2 st=turn(-angle*free)*local+vec2(845.,106.);
     st.y+=yBend;
     float leftBorder=mix(237.,243.4,cut(225.,266.,p.y));
     leftBorder-=15.*cut(302.,329.,p.y)+.402*max(0.,p.y-329.);
     float cutout=max(cut(138.,135.,p.y),cut(leftBorder+1.,leftBorder-1.,p.x));
     vec4 flow=crop(actor,st/vec2(1942.,809.));
     float trim=st.x-830.+.457*(st.y-178.);
     flow*=cut(1.,-2.,min(st.y-149.,trim))*box(st.x,502.,1028.,5.);
     vec4 base=crop(actor,p/vec2(1942.,809.))*box(p.x,0.,461.,1.);
     cutout*=cut(378.,369.,p.y);
     base*=1.-cutout;
     return flow+base*(1.-flow.a);
   }
   p.y+=lash*cut(443.,285.,p.y)*(13.*tide+31.*rise);
   p.x+=lash*cut(426.,290.,p.y)*(12.*tide+27.*rise);
   float hem=box(p.y,326.,492.,49.)*cut(260.,193.,p.x);
   hem*=f<1461.?1.:cut(395.,444.,p.y);
   if(f>1398.&&f<1491.)hem*=1.+1.52*sin(pi*e(1461.,1491.));
   p.y+=hem*(6.*tide+8.*rise);
   p.x+=hem*7.*rise;
 }else if(i==1){
   p.x=865.+(p.x-865.)*1.085;
 }else{
   p.y-=max(.0,p.x-1640.)*.399*cut(365.,234.,p.y);
   p.x=1550.+(p.x-1550.)*1.074;
 }
 vec4 c=crop(actor,p/vec2(1942.,809.));
 c*=box(p.x,x0,x1,1.);
 return c;
}
vec4 quiet(vec2 p){
 return cel((p-vec2(361.,777.))/.635+vec2(240.,787.),0);
}
