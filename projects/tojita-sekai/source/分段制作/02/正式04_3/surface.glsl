void tuneInk(vec2 p,vec3 c,inout vec4 typ){
 if(f<1846.)typ.rgb=mix(paper,dark,step(portEdge,0.));
 if(f>=2083.&&f<2111.)typ.rgb=paper;
 if(f>=2990.&&f<3150.&&p.x>600.&&p.x<1270.)typ.rgb=paper;
 if(f>=2865.&&f<3004.)typ.rgb=paper;
 if(f>=2400. && f<2594.){
   if(f>=2434.&&f<2504.&&p.x<1100.)typ.rgb=paper;
   if(f>=2504.&&f<2594.&&!(p.x>631.&&f<2521.))typ.rgb=mix(dark,paper,cut(1.,-1.,portEdge));
 }
 if(f>=2594.&&f<2605.&&p.x<585.)typ.rgb=paper;
 if(f>=2747.&&f<2769.&&p.x>1290.)typ.rgb=mix(dark,paper,cut(-2.,2.,p.y+64.-435.*(1.-e(2760.,2767.))));
 if(f>=2144. && f<2400.){
   if(f<2187.)typ.rgb=f<2175.?dark:mix(dark,paper,cut(-.008,.008,portEdge));
   else if(f<=2248.)typ.rgb=mix(paper,dark,cut(0.,3.,p.x-924.+982.*e(2230.,2246.)+.046*p.y));
   else typ.rgb=dark;
 }
}
