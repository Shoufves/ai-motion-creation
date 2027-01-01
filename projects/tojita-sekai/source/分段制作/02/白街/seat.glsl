vec3 bench(vec2 p){
 float train=e(1540.,1579.);
 float hold=e(1576.,1636.);
 float lift=e(1610.,1647.);
 // Keep the flower in the aperture, not in screen-centre. Once inside,
 // tilt past the standing flower to pick up the loose one on the next slat.
 vec2 pin=mix(vec2(1181.,426.),vec2(1006.,421.),train);
 pin+=vec2(-57.,-27.)*hold+vec2(-88.,49.)*lift;
 float mag=mix(.50,1.055,train)+.08*hold+.11*lift;
 vec2 s=(p-pin)/mag;
 vec2 q=vec2(1010.,447.)+s/(1.+dot(s,vec2(.000017,-.000031))*hold);
 vec2 st=q/sz;
 vec3 c=texture(basePic,fold(st)).rgb;
 float gust=e(1586.,1609.)-.80*e(1610.,1626.)+.54*e(1627.,1644.);
 float sway=.013*sin(.109*(f-1530.))+.121*gust+.025*sin(.22*f)*e(1597.,1614.);
 float curl=.22*sin(.13*f)+.8*sin(.23*f)*e(1596.,1615.);

 // Re-light only the existing dapple on the slats. Preserve screws and grain.
 vec2 h=q+vec2(-63.,12.)*(e(1577.,1609.)+.55*lift)+vec2(8.,6.)*sin(f*.105+q.y*.019);
 float sun=lum(texture(basePic,fold(h/sz)).rgb);
 float light=cut(.54,.86,sun);
 float seatMask=box(q.x,511.,1441.,70.)*box(q.y+.34*q.x,429.,1050.,92.);
 c+=seatMask*.105*(light-cut(.54,.86,lum(c)))*vec3(1.,.94,.93);
 c*=1.-.111*seatMask*e(1583.,1628.)*cut(.38,.0,noise(.009*h));
 // Directional cast of the head onto the adjacent slat with a short root contact.
 vec2 v=q-seed;
 vec2 back=vec2(v.x+v.y*.89,-v.y/.46);
 float shadow=textureLod(rootArt,stemPoint(seed+back,sway,curl)/sz,3.1).a;
 shadow*=cut(-5.,18.,v.y)*cut(179.,119.,v.y);
 float foot=exp(-dot(v/vec2(21.,7.),v/vec2(21.,7.)));
 c*=1.-vec3(.43,.41,.27)*(.74*shadow+.88*foot);
 c=over(c,plant(q,sway,curl));

 float beat=e(1605.,1618.);
 float up=e(1616.,1644.);
 float outward=e(1620.,1644.);
 vec2 at=chip+vec2(18.,-5.)*beat+vec2(221.,-307.)*up;
 at+=vec2(44.,-36.)*sin(pi*outward);
 at+=vec2(-37.,-109.)*e(1641.,1651.);
 float rot=-.13*beat-.69*up+.53*sin(pi*up)+1.23*e(1642.,1650.);
 float phase=up*4.61+.33*beat+1.34*e(1642.,1650.);
 vec2 dropped=vec2(at.x-16.-112.*up,chip.y+19.-24.*up);
 float low=petal(q,dropped,1.-.23*up,-.02-.4*up,.5,.1,1.4+up*3.8).a;
 c*=1.-vec3(.62,.53,.31)*low*.82*(1.-e(1618.,1638.));
 c=over(c,petal(q,at,1.+up*.45,rot,phase,beat,0.));
 // Gate the colour through the skirt first; keep the leafy corner off
 // the face and the mirrored image out of both earlier impressions.
 float bloomGate=cut(402.,214.,length((p-pin)*vec2(1.,1.30)));
 float inkGate=bloomGate*cut(242.,346.,p.y)+e(1555.,1572.);
 vec3 bluePrint=mix(vec3(.145,.218,.439),vec3(.241,.388,.736),lum(c));
 c=mix(bluePrint,c,sat(inkGate));
 return c*mix(vec3(.66,.74,.93),vec3(1.),.17*e(1541.,1562.)+.83*e(1566.,1579.));
}
