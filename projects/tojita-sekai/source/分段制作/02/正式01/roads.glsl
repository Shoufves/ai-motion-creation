// Intersect a pitched ray with the top of a deck and the wall below its front edge.
// Screen coordinates are in 1600x900. Local units = figure heights.
vec3 road(vec3 sky,vec2 p,vec2 origin,float h,float theta,float van,float z,float lo,float hi,float width,float light){
 float sn=sin(theta),cs=cos(theta);
 vec2 q=p-origin;
 float l=(origin.y-van)/h;
 float dy=max(.012,p.y-van);
 float x=q.x*l/dy;
 float y=z*(origin.y-p.y)/dy;
 float s=cs*x+sn*y;
 float across=cs*y-sn*x;
 float front=width*.5;
 
 float frontY=(sn*q.x/h-front)/max(.016,cs-sn*q.x/(z*h));
 float edgeY=van+(origin.y-van)/(1.+frontY/z);
 float sideX=(q.x/h*(1.+frontY/z)+front*sn)/cs;
 float unit=h/(1.+frontY/z);
 float down=(p.y-edgeY)/unit;
 float bridge=box(sideX,lo,hi,.004)*cut(-.005,.005,down)*cut(.015,.045,cs-sn*q.x/(z*h));
 float rep=mod(sideX+1.8,3.6)-1.8;
 float hole=length(vec2(rep, min(0.,down-2.12)));
 float solid=1.-cut(1.415,1.395,hole);
 vec3 rib=stone(vec2(sideX*141.,down*157.),.34);
 rib=mix(rib,stone(p,.026),cut(.06,.11,down)*.59);
 rib=mix(rib,pale,box(down,.121,.136,.005)*.83);
 rib=mix(rib,pink,box(sideX,lo+.1,lo+.235,.005)*cut(.52,.12,down));
 rib=mix(rib,paper,.76*cut(1.6,9.,down));
 vec3 c=mix(sky,rib,bridge*solid*cut(8.5,6.,down));
 float deck=box(across,-front,front,.018)*box(s,lo,hi,.008)*cut(van,van+2.,p.y);
 vec3 snowC=paperSnow(vec2(s*157.,across*166.));
 float path=across-.245*s-light+.052*sin(.037*f);
 // At the junction one oblique shaft is intercepted by three parallel levels.
 if(f>=1751. && f<1962.){
   float drift=r(1751.,1962.)*.47+e(1810.,1889.)*.53;
   float caustic=p.x+.86*(p.y-490.)-1090.+366.*drift;
   float offset=(h-83.)*6.*(1.-e(1826.,1888.));
   path=(caustic+offset+.6*sin(.05*f))* .0071;
 }
 float glint=lum(texture(mural,fold(vec2(s*.2-f*.002,(across+.6)*.78))).rgb);
 float broad=.24+.037*sin(1.6*s-.041*f)+.07*glint;
 snowC=mix(snowC,vec3(.015,.36,.97)+glint*vec3(.19,.381,.06),.87*band(path,broad,.028+.04*glint));
 snowC=mix(snowC,vec3(.27,.49,.97),.36*band(path,broad*1.54,.33));
 snowC=mix(snowC,paper,.58*cut(.92,1.,glint)*band(path,.237,.021));
 snowC=mix(snowC,paper,band(path-broad,.013,.008));
 snowC=mix(snowC,vec3(.63,.685,.829),.62*band(mod(s+1.82,3.6)-1.8,.007,.005));
 snowC=mix(snowC,pink,.97*box(s,.47,.58,.006)*cut(.36,.62,abs(across)));
 if(f>=1751. && f<1962.){
    float d=p.x+.86*(p.y-490.)-1090.+366.*(r(1751.,1962.)*.47+e(1810.,1889.)*.53);
    d+=(h-83.)*6.*(1.-e(1826.,1888.));
    c=mix(c,c*vec3(.6,.77,.93)+vec3(.03,.19,.53),.8*bridge*solid*band(d,39.,5.)*cut(1.75,.0,down));
 }
 c=mix(c,snowC,deck);
 return mix(c,sky,max(.94*cut(5.,hi,sideX)*bridge,.95*cut(4.5,hi,s)*deck));
}
vec3 stand(vec3 c,vec2 p,vec2 anchor,float h,float theta,float van,float z,float s,float air,float dir){
 vec2 x=vec2(cos(theta),sin(theta))*s;
 float size=h/(1.+x.y/z);
 vec2 base=vec2(anchor.x+size*x.x,van+size/h*(anchor.y-van));
 return figureAt(c,p,base,size,air,dir,cos(theta)-x.x*sin(theta)/(z+x.y),dir*sin(theta)/(z+x.y),van);
}
vec3 stride(vec2 p){
 float t=r(1493.,1575.);
 vec2 start=vec2(539.-52.*t,627.+27.*t);
 float h=205.-24.*t;
 vec2 uv2=(p-vec2(760.,410.))/plate*(.89-.08*t)+vec2(.475+.035*t,.51);
 vec3 bg=mix(texture(gorge,uv2).rgb,paper,.24);
 bg=mix(bg,vec3(.836,.876,.957),.58*cut(400.,787.,p.y));
 float ang=.72;
 float van=173.;
 float z=6.6;
 bg=mix(bg,paper,.43*cut(870.,163.,p.x)*cut(489.,142.,p.y));
 vec3 c=road(bg,p,start,h,ang,van,z,-3.41,26.,2.15,-.087);
 c=stand(c,p,start,h,ang,van,z,travel,.065,1.);
 return c;
}
vec3 emptyPlatform(vec2 p){
 float t=r(1575.,1645.);
 float leave=e(1575.,1622.);
 vec2 q=(p-vec2(1046.+201.*leave,571.+46.*t))/(2.28+.181*t)+vec2(641.,760.);
 vec4 ledge=texture(terrace,q/plate);
 vec3 bg=mix(ledge.rgb,pigment(q/plate),ledge.a);
 vec3 c=mix(bg,paper,.092);
 vec2 at=vec2(641.,760.);
 // The reverse angle looks back along the same deck. The pink ends are on the hinge.
 vec3 link=road(c,q,at,106.,.34,672.,9.,-.67,28.,1.78,-.087);
 c=mix(c,link,cut(625.,670.,q.x)*cut(795.,751.,q.y-.03*(q.x-644.)));
 float a=box(q.y,756.2,766.8,1.1)*cut(697.,659.,q.x);
 float dx=q.x+.716*(q.y-757.)-649.-20.*t;
 c=mix(c,vec3(.035,.38,.95),(.09+.56*band(dx,17.,8.))*a);
 for(int n=0;n<4;n++){
    float v=float(n);
    vec2 pt=vec2(632.+27.*v,761.-1.65*v+mod(v,2.)*2.);
    c=mix(c,vec3(.174,.236,.482),.79*capsule(q,pt,vec2(7.3,1.76)));
    c=mix(c,dark,.6*capsule(q,pt-vec2(6.,0.),vec2(1.77,1.29)));
 }
 c=stand(c,q,at,106.,.34,672.,9.,travel,.081,1.);
 vec2 twig=turn(-.16+.057*sin(.054*f))*(p-vec2(-77.+157.*leave,987.))/.49+vec2(103.,861.);
 return over(c,crop(stem,twig/vec2(1672.,941.)));
}
vec3 city(vec2 p){
 float t=r(2158.,2313.);
 float lift=e(2158.,2260.);
 vec2 rel=turn(.25*(1.-lift)-.053*t)*(p-vec2(861.,495.))/plate;
 vec2 w=vec2(.49+.035*t,.53)+rel*(.51+.319*lift);
 float layer=cut(.68,.93,w.y+.11*abs(w.x-.5));
 w+=vec2(.038,-.053)*layer*(t-.4);
 vec3 a=texture(crater,fold(w)).rgb;
 vec3 c=mix(a,print(a,vec3(.02,.095,.365),paper),.38);
 c=pow(c,vec3(1.52,1.42,1.17));
 float beam=w.x+.30*w.y-.84;
 float bd=beam+.005*sin(.027*f);
 float width=.011+.028*w.y;
 float pool=lum(texture(mural,fold(w*vec2(6.,2.)+vec2(f*.005,0))).rgb);
 c=mix(c,vec3(.009,.28,.95)+vec3(.25,.4,.08)*pool,cut(.75,.998,lum(a))*.71*band(bd,width,.004)*cut(.84,.51,w.y));
 c=mix(c,paper,.76*band(bd+width,.0006,.0013)*cut(.8,.47,w.y));
 c=mix(c,vec3(.229,.49,.96),.19*band(beam,.044,.035)*cut(.803,.57,w.y));
 c=mix(pow(mix(a,print(a,vec3(.02,.095,.365),paper),.38),vec3(1.52,1.42,1.17)),c,e(2157.,2178.));
 vec2 q=turn(-.22)*(p-vec2(833.,482.));
 q.y-=.000296*q.x*q.x;
 float v=q.y-(-257.+948.*lift-111.*t);
 vec3 near=stone(q,.092);
 near=mix(near,paper,cut(12.,4.,v));
 float thick=298.-171.*lift;
 float hole=length(vec2(mod(q.x+668.*t,thick*1.4)-.7*thick,min(0.,v-1.04*thick)));
 float fade=cut(-.9,.9,v)*cut(.576*thick-1.,.576*thick+1.,hole);
 return mix(c,near,fade);
}
