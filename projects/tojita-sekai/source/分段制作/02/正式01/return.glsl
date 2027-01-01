vec3 corridor(vec2 p){
 float t=r(2739.,2874.);
 vec2 q=vec2(1600.-p.x,p.y);
 vec2 w=q/plate;
 float drift=e(2743.,2854.);
 vec2 u=w*.73+vec2(.043+.208*t,.125);
 vec3 b=texture(cliff,u).rgb;
 float bandX=u.x+.17*u.y-.702;
 b=mix(b,cobalt,band(bandX,.023,.001)*(1.-e(2767.,2832.)));
 b=mix(b,vec3(.128,.199,.507),.13+.48*drift);
 float walk=travel-23.;
 vec2 o=vec2(611.-224.*t,692.+30.*drift);
 vec3 c=road(b,q,o,141.,.089,467.,19.,-13.,21.,2.31,2.+drift);
 c=stand(c,q,o,141.,.089,467.,19.,walk,.081,1.);
 vec2 side=q+vec2(1490.*t-.183*q.y,0.);
 float x=mod(side.x,1731.);
 float wall=box(x,97.,399.,.92);
 c=mix(c,stone(vec2(x,side.y),.066),wall);
 c=mix(c,stone(side,.33),box(x,398.,456.,.8));
 c=mix(c,paper,band(x-455.,1.1,.65));
 return c;
}
vec3 otherEye(vec2 p){
 float t=r(2874.,2992.);
 float drop=e(2886.,2948.);
 float rise=e(2943.,2996.);
 vec2 q=turn(.029+.168*drop-.093*rise)*(p-vec2(949.-111.*t,351.+67.*drop))/(1.22+.125*t)+vec2(946.,415.);
 float hair=cut(1051.,1450.,q.x);
 q.y+=hair*(33.*sin(.063*f-.009*q.x)+36.*rise);
 q.x+=hair*11.*sin(.073*f+.014*q.y);
 vec2 d=q-vec2(945.,409.);
 float region=band(d.x,81.,16.)*band(d.y,57.,21.);
 q.y+=region*(.279*d.y-11.*drop+5.*rise);
 q.x+=region*8.*rise;
 vec3 a=texture(turnPic,clamp(q/plate,0.,1.)).rgb;
 vec3 room=texture(chamber,.7*uv+vec2(.22-.105*t,.14)).rgb;
 float wall=lum(room);
 float mask=cut(.042,.192,lum(a));
 vec3 c=mix(vec3(.053,.079,.225),vec3(.277,.371,.661),wall);
 vec3 paint=mix(vec3(.146,.185,.365),vec3(.877,.885,.959),a);
 paint=mix(paint,vec3(.663,.731,.904),.35*region*cut(.89,.47,a.r));
 float line=p.y-.127*p.x-874.+733.*rise;
 paint=mix(paint,paint*vec3(.442,.544,.84),.85*cut(-9.,-29.,line));
 paint=mix(paint,vec3(.165,.594,1.),.69*band(line,21.,6.));
 paint+=vec3(.08,.15,.217)*rise*region;
 c=mix(c,paint,mask);
 return c;
}
vec3 mirrorWalk(vec2 p){
 float t=r(2992.,3120.);
 float a=e(3004.,3086.);
 float yaw=.124-.223*a;
 vec2 q=turn(yaw)*(p-vec2(800.,477.));
 float floorY=94.+31.*t;
 float side=q.y-floorY;
 vec2 grid=q/plate+.5;
 vec3 imprint=texture(cliff,fold(grid*.799+vec2(.057*t,.07))).rgb;
 float brightness=lum(imprint);
 float halftone=cut(-.06,.09,brightness-.58-.206*sin(.59*q.x)*cos(.58*q.y));
 vec3 wall=mix(vec3(.017,.055,.221),vec3(.172,.288,.571),halftone*.52+.48*brightness);
 float u=mod(q.x+1035.+247.*t,521.);
 wall=mix(wall,dark,box(u,339.,451.,.8));
 wall=mix(wall,pale,.65*band(u-454.,1.,.73));
 vec3 floorC=mix(paper,vec3(.69,.757,.93),.23*(1.-halftone)+.33*cut(204.,0.,side));
 vec3 c=mix(wall,floorC,cut(-.74,.74,side));
 float seam=q.x+1.283*side-389.+193.*a;
 float flare=27.+.2*side;
 float reflected=band(seam,flare,1.1)*cut(-4.,.1,side)*e(3000.,3028.);
 vec3 g=outside(vec2(uv.x,.92-uv.y)*1.77);
 c=mix(c,g,reflected);
 c=mix(c,paper,.78*band(seam+flare+8.,3.,.76)*cut(0.,10.,side)*a);
 // The left-going traveller was in the glass. Its advancing bevel turns
 // her reflection into the person walking right, without reversing her gait.
 float M=travel-27.075;
 float center=-213.+183.*M-88.*t;
 vec2 point=vec2(center,floorY+20.);
 float flip=e(2992.,3077.);
 float pane=q.x+.13*side+834.-1850.*flip;
 float rx=-78.+42.*t;
 vec2 mirrored=vec2(2.*center+(rx-center)-q.x,q.y);
 vec2 view=mix(q,mirrored,step(0.,pane));
 vec2 echo=vec2(view.x,2.*point.y-view.y);
 vec3 shade=figureAt(c,echo,point,183.,.08,1.,1.,0.,0.);
 c=mix(c,shade,.46*cut(20.,67.,side));
 c=figureAt(c,view,point,183.,.04,1.,1.,0.,0.);
 c=mix(c,c.bgr*vec3(.73,.83,1.)+vec3(.0,.08,.377),.41*cut(.0,5.,pane));
 c=mix(c,pale,band(pane,4.,1.));
 c=mix(c,stone(q,.079),band(pane+52.,46.,.9));
 c=mix(c,vec3(.99,.98,.94),band(pane+95.,1.7,.83));
 return c;
}
vec3 exitSign(vec2 p){
 float t=r(3120.,3261.);
 float advance=e(3199.,3261.);
 vec2 q=(p-vec2(800.,450.))/(1.+.207*advance)+vec2(800.+367.*advance,450.+115.*advance);
 vec3 c=mix(stone(q,.052),vec3(.019,.046,.186),.55);
 // Use the same counterform with and without ink. No second moving frame.
 vec2 h=q-vec2(1092.,429.);
 float gate=max(abs(h.x)-269.,abs(h.y)-267.);
 float bevel=max(abs(h.x+9.)-253.,abs(h.y+9.)-253.);
 vec2 sky=q/plate*vec2(.77,.56)+vec2(-.065-.086*t,.057);
 sky.y+=.002*sin(.08*f+308.*sky.y)*cut(.47,.91,sky.y);
 vec3 glass=texture(water,clamp(sky,0.,1.)).rgb;
 float gleam=h.x+1.13*h.y+66.;
 glass=mix(glass,paper,.55-.48*advance);
 glass=mix(glass,outside(uv+vec2(.13*t,.0)),band(gleam,65.,1.)*(1.-advance)*.82);
 c=mix(c,stone(q,.53),cut(.8,-.75,gate));
 c=mix(c,glass,cut(.74,-.74,bevel));
 c=mix(c,paper,box(gate,-4.,18.,.8));
 // The lintel and the two square stems carry the weight of a Mincho 'kuchi'.
 c=mix(c,paper,box(abs(h.x),254.,290.,.84)*box(h.y,-285.,296.,.84));
 c=mix(c,paper,box(h.x,252.,302.,.84)*band(h.y+274.+.44*(h.x-277.),10.,1.));
 float land=q.y-725.;
 vec3 ground=mix(paper,vec3(.447,.568,.865),.73*cut(205.,0.,land));
 float hit=q.x+.86*land;
 ground=mix(ground,vec3(.063,.236,.716),box(hit,818.,1370.,1.5)*.77);
 ground=mix(ground,vec3(.496,.881,1.),.82*band(hit-856.,17.,1.));
 c=mix(c,ground,cut(-.5,.5,land));
 float x=473.+(travel-28.335)*186.;
 c=figureAt(c,q,vec2(x,746.),186.,.05,1.,1.,0.,0.);
 return c;
}
vec3 ocean(vec2 p){
 float across=e(3261.,3428.);
 float run=r(3261.,3450.);
 float depart=e(3321.,3420.);
 float roll=.168*(1.-e(3275.,3435.));
 vec2 q=turn(-roll)*(p-vec2(840.,470.));
 float z=1.186-.114*across+.047*run;
 vec2 w=q/plate/z+vec2(.464+.09*run,.429+.031*run);
 float wave=cut(.47,.82,w.y);
 float wave2=noise(w*vec2(8.,202.)+vec2(-.037*f,.02*f));
 w+=vec2(.012*wave2,.00193*sin(215.*w.y-.12*f)+.0025*wave2)*wave;
 vec3 b=texture(water,fold(w)).rgb;
 b+=.141*wave*cut(.49,.91,lum(b))*wave2;
 b=mix(b,vec3(.716,.806,.963),.16*cut(.62,.91,w.y));
 float line=174.+547.*e(3329.,3432.);
 vec3 c=b;
 if(f<3432.){
    float u=r(3261.,3346.);
    float x=533.+(travel-31.238)*148.-54.*u-864.*depart;
    vec2 platform=vec2(q.x+840.,q.y);
    c=mix(b,stone(q,.1),cut(line+.4,line+2.,q.y));
    c=mix(c,paper,box(q.y,line,line+93.,1.));
    float mark=1028.-54.*u-864.*depart;
    c=mix(c,pink,box(platform.x,mark,mark+16.,.7)*box(q.y,line,line+94.,.7));
    c=figureAt(c,platform,vec2(x,line+38.),148.,.049,1.,1.,0.,0.);
    float d=p.x-171.+455.*e(3261.,3324.)-.15*p.y;
    c=mix(c,stone(p,.07),cut(.9,-.8,d));
    c=mix(c,pale,band(d+8.,5.,.85));
 }
 return c;
}
