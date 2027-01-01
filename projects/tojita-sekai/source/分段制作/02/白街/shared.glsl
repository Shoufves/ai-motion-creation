uniform sampler2D petalArt,rootArt,basePic;
const vec2 sz=vec2(1672.,941.);
const vec2 seed=vec2(878.,735.);
const vec2 chip=vec2(1075.,730.);

// The upper and lower lips lead one another as the petal rolls over.
vec4 petal(vec2 p,vec2 at,float scale,float angle,float phase,float lift,float lod){
 vec2 d=turn(-angle)*(p-at)/scale;
 float roll=cos(phase);
 d.y-=lift*(.0054*d.x*d.x-8.)*sin(phase);
 d.x-=.23*d.y*sin(phase);
 d.y*=sign(roll)/(.24+.76*abs(roll));
 vec2 st=(chip+d)/sz;
 vec4 a=texture(petalArt,st,lod);
 float edge=cut(.4,-.75,roll)*lift;
 a.rgb=mix(a.rgb,a.rgb*vec3(.962,.741,.875),edge);
 a.rgb+=lift*vec3(.024,.042,.062)*a.a*cut(22.,-21.,d.y);
 return a;
}
// A rooted bending stalk. The head keeps its volume, the base is fixed.
vec2 stemPoint(vec2 q,float sway,float curl){
 vec2 v=q-seed;
 float free=cut(0.,-305.,v.y);
 v=turn(-sway*(.19+.81*free))*v;
 vec2 bloom=v-vec2(132.,-292.);
 float head=cut(-179.,-233.,v.y);
 v+=head*(turn(-.032*curl)*bloom-bloom);
 v.y+=head*curl*(3.1+1.1*sin(v.x*.041));
 return seed+v;
}
vec4 plant(vec2 p,float angle,float curl){
 return crop(rootArt,stemPoint(p,angle,curl)/sz);
}
vec2 path(vec2 a,vec2 b,vec2 c,vec2 d,float t){
 return mix(mix(mix(a,b,t),mix(b,c,t),t),mix(mix(b,c,t),mix(c,d,t),t),t);
}
// Track in full plate pixels. Neither lens cut restarts the vane-bound arc.
vec2 course(){
 if(f<1669.)return path(vec2(1198.,274.),vec2(1163.,195.),vec2(1109.,317.),vec2(1080.,379.),r(1650.,1669.));
 if(f<1691.)return path(vec2(1080.,379.),vec2(1046.,451.),vec2(855.,507.),vec2(791.,566.),r(1669.,1691.));
 if(f<1728.)return path(vec2(791.,566.),vec2(686.,665.),vec2(812.,668.),vec2(716.,627.),r(1691.,1728.));
 if(f<1749.)return path(vec2(716.,627.),vec2(659.,603.),vec2(660.,642.),vec2(661.,644.),r(1728.,1749.));
 if(f<1764.)return path(vec2(661.,644.),vec2(686.,481.),vec2(757.,516.),vec2(882.,482.),r(1749.,1764.));
 if(f<1783.)return path(vec2(882.,482.),vec2(1037.,436.),vec2(971.,344.),vec2(904.,279.),r(1764.,1783.));
 if(f<1798.)return path(vec2(904.,279.),vec2(851.,227.),vec2(846.,57.),vec2(1047.,89.),r(1783.,1798.));
 return path(vec2(1047.,89.),vec2(1342.,136.),vec2(1459.,179.),vec2(1725.,-74.),r(1798.,1820.));
}
vec4 carrierPetal(vec2 p){
 float t=f-1650.;
 float phase=6.28+.142*t+.56*sin(t*.12)+1.65*e(1748.,1767.);
 float spin=.41-.88*e(1654.,1676.)+.52*sin(t*.139)+.63*e(1718.,1743.)-1.19*e(1749.,1767.);
 float mag=1.82-1.17*e(1649.,1682.)-.1*e(1682.,1716.)+.23*e(1745.,1762.)-.53*e(1766.,1819.);
 vec4 a=petal(p,course(),mag,spin,phase,1.,0.);
 a.rgb*=mix(vec3(1.),vec3(.967,.664,.761),e(1650.,1663.));
 return a;
}
