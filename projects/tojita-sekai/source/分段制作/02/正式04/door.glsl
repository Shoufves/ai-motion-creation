// Working outside sheet. The same view of the landing is continuous across all three apertures.
vec3 blank(vec2 p){
 float walk=e(1483.,1557.);
 float flow=1133.*walk+146.*r(1445.,1550.);
 vec2 led=turn(.158)*(p+vec2(flow,0.));
 float tint=lum(texture(cliff,fold(.142+led/vec2(1790.,1209.))).rgb);
 vec3 c=mix(vec3(.767,.821,.931),vec3(1.,.997,.97),.59+.41*tint);
 float b=p.y-765.-p.x*.033;
 c=mix(c,vec3(.173,.263,.547)+.28*(tint-.56),cut(-1.,1.,b));
 c=mix(c,vec3(.067,.14,.389)+.24*(tint-.56),cut(33.,34.,b));
 float edge=led.x+.063*led.y;
 float rail=band(edge-1610.,26.,1.)+.66*band(edge-1646.,4.,1.);
 c=mix(c,pink,rail*box(b,17.,163.,1.));
 float ice=led.x-.56*led.y-1240.;
 float rim=p.x-.73*p.y-(771.-1663.*e(1459.,1497.));
 vec3 snowShadow=mix(vec3(.095,.199,.457),vec3(.291,.449,.72),tint);
 vec3 wall=texture(organ,.14+.63*uv+vec2(.133*walk,.0)).rgb;
 snowShadow=mix(snowShadow,wall*.721,.48);
 c=mix(c,snowShadow,cut(4.,-4.,rim)*cut(-1.,-3.,b));
 c=mix(c,paper,band(rim,2.,1.));
 c=mix(c,pale,.48*band(ice,74.,2.)+.52*band(ice+170.,11.,1.));
 c=mix(c,vec3(.69,.762,.915),.64*cut(196.,198.,ice));
 float ridge=brush(p-vec2(173.+walk*1979.,597.-walk*415.),vec2(2412.,416.),-43.,141.);
 c=mix(c,paper,ridge);
 return c;
}
vec3 doors(vec2 p){
 float move=e(1547.,1579.);
 vec2 mouth=vec2(1210.,427.);
 vec2 pin=mix(mouth,vec2(800.,453.),e(1545.,1572.));
 float optical=1./(1.-.974*move);
 vec2 q=mouth+turn(.19*sin(pi*move))*(p-pin)/optical;
 vec3 outScene=blank(q);
 vec4 a=quiet(q);
 float glint=e(1439.+.012*(777.-q.y),1453.+.004*(777.-q.y));
 glint+=.297*box(f,1446.,1450.,3.)*cut(354.,278.,q.y)*cut(.47,.81,lum(a.rgb))*cut(422.,344.,q.x);
 glint=sat(glint);
 float pearl=cut(263.,365.,777.-q.y)*e(1460.,1482.)*cut(423.,383.,q.x);
 a.rgb*=mix(vec3(1.),vec3(.792,.853,.969),pearl);
 vec3 c=over(outScene,vec4(mix(vec3(.07,.135,.334)*a.a,a.rgb,glint),a.a));
 float gust=e(1438.,1497.);
 vec2 wind=q-vec2(-550.+1828.*gust,566.-357.*gust);
 // The bright quill passes behind her. Keep clear air in front of the profile.
 float gap=length((q-vec2(395.,319.))/vec2(127.,103.));
 float breath=1.-.989*cut(1.54,.661,gap)*e(1449.,1455.)*(1.-e(1465.,1473.));
 c=mix(c,paper,brush(turn(.186)*wind,vec2(1544.,246.),-73.,-136.)*.93*breath*(1.-a.a*(1.-e(1476.,1491.))));
 if(f<1491.)return c;
 vec4 b=cel((q-vec2(691.,793.))/.765+vec2(868.,788.),1);
 vec4 d=cel((q-mouth)/.966+vec2(1517.,393.),2);
 float k0=e(1491.,1496.);
 float k1=e(1504.,1506.);
 float k2=e(1521.,1523.);
 float matte=max(k0*a.a,max(k1*b.a,k2*d.a));
 vec3 next=abyss(p);
 vec3 ink=mix(vec3(.018,.047,.194),vec3(.151,.347,.763),lum(next));
 vec3 proof=mix(ink,next,.26+.74*e(1523.,1554.));
 return mix(c,proof,matte);
}
float sweepLine(vec2 p){
 return p.y+.36*p.x-(1544.-1600.*e(1421.,1461.));
}
vec3 scene(vec2 p){
 if(f<1330.)return aperture(p);
 if(f<1425.)return rollSnow(p);
 if(f<1461.){
   // The old plane rolls over the sole before the lifted face turns into the light.
   float h=sweepLine(p);
   vec3 field=mix(rollSnow(p),doors(p),cut(-8.,8.,h));
   return mix(field,pale,.32*band(h+3.,2.,6.)*cut(411.,555.,p.x));
 }
 return doors(p);
}
