uniform sampler2D overhang;

vec3 matchingSky(vec2 p,float travelUp){
 // Same wall pigment and physical scale as the shot of the outstretched hand.
 float pitch=.071,pan=.035,roll=-.079;
 vec2 axle=vec2(1387.,711.);
 vec2 origin=axle-turn(-roll)*1590.*vec2(.789,-.743);
 vec2 screen=turn(roll)*(p-origin);
 float focal=2815.;
 float sn=sin(pan),cs=cos(pan),a=sin(pitch),b=cos(pitch);
 vec3 X=vec3(cs,0.,-sn),Y=vec3(-sn*a,b,-cs*a),Z=vec3(sn*b,a,cs*b);
 vec3 cam=vec3(-.164,.799,-.799)-Z*focal*.192/1590.;
 vec3 ray=Z+(X*screen.x+Y*screen.y)/focal;
 vec3 m=cam-ray*cam.z/ray.z;
 vec2 pos=m.xy;
 return pigment(fold(vec2(.731,.332)+pos*vec2(.077,.128)+vec2(-.036,.028)*travelUp));
}
vec3 scene(vec2 p){
 float open=e(1771.,1811.);
 float aim=e(1798.,1846.);
 float turnUp=.27*r(1774.,1846.)+.44*open+.29*aim;
 vec2 st=(p-vec2(807.,442.+234.*turnUp))/(1.057+.148*turnUp)+vec2(825.,471.);
 // The vault passes behind the raised canopy; only the hanging tips move.
 vec3 vault=texture(basePic,abs(st)/sz).rgb;
 vec3 cloud=matchingSky(p,1.-aim);
 float milk=e(1796.,1846.);
 vec3 c=mix(vault,cloud,milk*mix(cut(694.,440.,st.y),1.,e(1823.,1845.)));
 vec2 post=(p-vec2(-381.*turnUp,-164.*turnUp)-vec2(-488.,-279.)*e(1803.,1840.))/(1.018+turnUp*.21);
 float dangling=cut(523.,696.,post.x+post.y)*cut(575.,297.,post.x);
 post.x+=dangling*(5.*sin(.149*f+.019*post.y)+18.*e(1789.,1817.));
 c=over(c,crop(overhang,post/sz));
 float track=.31*open+.69*aim;
 vec2 axle=mix(vec2(1215.,246.),vec2(1387.,711.),track);
 axle+=vec2(-62.,112.)*sin(pi*track);
 float size=162.+218.*track;
 float roll=-.155+.076*track;
 float swing=.064*sin(5.1*e(1794.,1833.))*e(1792.,1811.)*(1.-aim);
 vec2 foot=axle+turn(-roll)*vec2(0.,5.64*size);
 c=vane(c,p,foot,size,roll,-.468+swing,4.64);

 c=over(c,carrierPetal(p));
 return c;
}
