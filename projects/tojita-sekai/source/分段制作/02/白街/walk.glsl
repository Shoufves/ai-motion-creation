uniform sampler2D arcade,clump,linden,flowerbed;
const vec2 vanish=vec2(1076.,542.);

// Each plane is specified by its inverse depth gradient in the original view.
// All surfaces use the same moving centre and the same truck through the street.
vec2 intersectPlane(vec2 ray,vec2 motion,vec2 normal){
 return vanish+ray+motion*(dot(ray,normal)/(1.-dot(motion,normal)));
}
vec3 scene(vec2 p){
 float t=r(1650.,1774.);
 float advance=.33*e(1646.,1699.)+.23*t+.44*e(1690.,1789.);
 float catchUp=e(1748.,1785.);
 vec2 pin=vec2(1032.-102.*advance,513.+16.*advance+73.*catchUp);
 float zoom=1.102-.054*e(1650.,1703.)+.114*e(1734.,1781.);
 vec2 ray=(p-pin)/zoom;
 vec2 motion=vec2(-104.,-17.)*advance-ray*(.285*advance+.047);
 vec2 road=intersectPlane(ray,motion,vec2(0.,1./300.));
 vec2 west=intersectPlane(ray,motion,vec2(-.000171,0.));
 vec2 east=intersectPlane(ray,motion,vec2(.00053,0.));
 vec2 backdrop=vanish+ray;
 // Intersect the floor, the two side walls, and the arcade of the platform.
 float line=542.+max(0.,1076.-west.x)*.048;
 vec2 bg=mix(backdrop,west,cut(1065.,540.,west.x));
 bg=mix(bg,east,cut(1180.,1310.,east.x)*(1.-box(east.x,1293.,1539.,29.)*box(east.y,343.,503.,35.)));
 vec2 ground=mix(bg,road,cut(line-9.,line+14.,road.y));
 vec3 c=texture(basePic,ground/sz).rgb;
 float gust=e(1652.,1677.)-.61*e(1678.,1701.)+.68*e(1714.,1748.);
 float blowing=sin(.12*f+west.x*.008)*.5+gust;
 vec2 tree=intersectPlane(ray,motion,vec2(-.000194,0.));
 tree.x+=cut(493.,34.,tree.y)*(3.3*blowing+2.7*sin(f*.097+tree.y*.047));
 c=over(c,crop(linden,tree/sz));
 vec2 bay=east;
 float tendril=box(bay.x,1597.,1675.,13.)*box(bay.y,233.,514.,37.);
 bay.x+=tendril*blowing*3.*sin(.008*bay.y-.048*f);
 c=over(c,crop(arcade,bay/sz));
 vec2 stool=seed+(east-vec2(1443.,548.))/.071;
 c=over(c,plant(stool,-.073*gust,.75*sin(.145*f)));

 // Depth increases towards the bottom of each clump. The ground contact
 // stays registered; the flower heads sit at their roots' depth, not the road's.
 float depth=sat((1077.-road.x)/822.);
 float bedBottom=542.+410.*depth*depth;
 float high=cut(bedBottom+18.,bedBottom-128.,road.y);
 float living=e(1642.,1682.)+.39*e(1730.,1750.);
 float push=cut(1020.,320.,road.x)*high;
 vec2 root=intersectPlane(ray,motion,vec2(-.00154,.00021));
 vec2 bed=mix(road,root,cut(1037.,548.,road.x));
 float breathe=sin(.112*f-.0055*bed.x-.009*bed.y);
 bed.x+=push*(11.*living+7.*breathe+3.*sin(.14*f+.023*bed.x));
 bed.y+=push*(4.7*breathe+1.);
 vec4 border=crop(flowerbed,bed/sz);
 c=over(c,border);
 // The one lifted petal, passing behind the very close flowers.
 vec2 a=course();
 vec2 contact=vec2(a.x-32.+22.*e(1723.,1749.),768.-107.*e(1691.,1749.));
 float shade=petal(p,contact,.544,.14,.83,.1,1.28+1.45*(1.-e(1704.,1732.))).a;
 c*=1.-vec3(.46,.39,.24)*shade*e(1659.,1693.)*(1.-e(1749.,1756.));
 c=over(c,carrierPetal(p));

 float passer=e(1646.,1740.);
 vec2 driftNear=vec2(1090.+777.*passer,626.+410.*passer);
 vec2 close=vec2(1250.,159.)+(p-driftNear)/(.834+passer*.53);
 close.x+=cut(801.,100.,close.y)*(33.*gust+19.*sin(.085*f+close.x*.005));
 c=over(c,crop(clump,close/sz));
 return c;
}
