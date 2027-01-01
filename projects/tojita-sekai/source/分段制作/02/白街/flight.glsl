// Live full-frame plate for every frame, with no still projection at the towers.
uniform sampler2D streetPlate;

vec2 carried(){
 // The first point and tangent are the F1650 continuation of the seat lens.
 if(f<1667.)return path(vec2(1198.,274.),vec2(1172.,212.),vec2(1015.,256.),vec2(878.,342.),r(1650.,1667.));
 if(f<1684.)return path(vec2(878.,342.),vec2(741.,428.),vec2(553.,379.),vec2(549.,432.),r(1667.,1684.));
 if(f<1704.)return path(vec2(549.,432.),vec2(544.,494.),vec2(764.,563.),vec2(839.,469.),r(1684.,1704.));
 if(f<1722.)return path(vec2(839.,469.),vec2(906.,384.),vec2(1082.,409.),vec2(920.,509.),r(1704.,1722.));
 if(f<1739.)return path(vec2(920.,509.),vec2(767.,603.),vec2(667.,471.),vec2(661.,505.),r(1722.,1739.));
 if(f<1749.)return path(vec2(661.,505.),vec2(657.,525.),vec2(701.,561.),vec2(721.,562.),r(1739.,1749.));
 if(f<1764.)return path(vec2(721.,562.),vec2(751.,357.),vec2(901.,454.),vec2(969.,291.),r(1749.,1764.));
 if(f<1779.)return path(vec2(969.,291.),vec2(1037.,128.),vec2(1109.,302.),vec2(1065.,398.),r(1764.,1779.));
 if(f<1797.)return path(vec2(1065.,398.),vec2(1012.,513.),vec2(1122.,619.),vec2(1124.,456.),r(1779.,1797.));
 if(f<1808.)return path(vec2(1124.,456.),vec2(1125.,356.),vec2(1011.,252.),vec2(1128.,169.),r(1797.,1808.));
 return path(vec2(1128.,169.),vec2(1256.,78.),vec2(1502.,321.),vec2(1707.,-54.),r(1808.,1820.));
}

vec3 windblown(vec2 p,vec3 c){
 if(f>=1820.)return c;
 vec2 a=carried();
 float t=f-1650.;
 float roll=6.28+.15*t+.23*sin(.17*t)+1.12*e(1748.,1764.)+.62*e(1788.,1798.);
 float angle=.41-.97*e(1650.,1667.)+.51*sin(t*.16)+.55*e(1711.,1727.)-.97*e(1749.,1766.);
 float size=1.82-1.10*e(1650.,1676.)+.38*e(1687.,1702.)-.48*e(1703.,1724.);
 size+=.12*e(1731.,1747.)*(1.-e(1750.,1760.));
 size+=.18*e(1739.,1756.)-.29*e(1756.,1773.)+.29*e(1786.,1796.)-.55*e(1797.,1816.);
 // A compact shadow just over the blossoms, released by the gust at F1750.
 float bed=e(1733.,1746.)*(1.-e(1749.,1757.));
 if(bed>0.){
   vec2 foot=vec2(a.x-17.,587.+34.*e(1749.,1757.));
   float ink=petal(p,foot,.58,angle*.52,.36,.1,2.1).a;
   c*=1.-vec3(.39,.37,.23)*ink*bed;
 }
 vec4 a4=petal(p,a,size,angle,roll,1.,0.);
 float sunlight=sin(.157*t+.9);
 vec3 tinted=mix(vec3(.873,.492,.676),vec3(1.,.725,.792),.48+.41*sunlight);
 a4.rgb*=mix(vec3(1.),tinted,e(1650.,1662.));
 return over(c,a4);
}
vec3 scene(vec2 p){
 vec3 c=texture(streetPlate,uv).rgb;
 // At the clearing, the lavender paint on the receiving cloud catches first
 // in the bright areas. The plate still moves underneath, up to the last frame.
 if(f>1820.){
    float glaze=e(1820.,1846.);
    vec3 ceiling=matchingSky(p,1.-glaze);
    float edge=lum(ceiling)-.73+.22*(uv.x-.5);
    float coat=cut(.0,1.,glaze+glaze*(1.-glaze)*edge*2.1);
    c=mix(c,ceiling,coat);
 }
 if(f>=1788.){
    // Come from under the right tower, below its silhouette, then allow
    // the fork to pivot and settle into the exact palm-shot camera.
    float entry=e(1788.,1810.);
    float hand=e(1806.,1846.);
    vec2 axle=vec2(1448.,1085.)+vec2(-163.,-477.)*entry+vec2(102.,103.)*hand;
    float span=156.+92.*entry+132.*hand;
    float roll=-.23+.098*entry+.053*hand;
    float swing=.096*sin(6.28*e(1797.,1832.))*e(1797.,1808.)*(1.-hand);
    vec2 base=axle+turn(-roll)*vec2(0.,5.64*span);
    c=vane(c,p,base,span,roll,-.468+swing,4.64);
 }
 return windblown(p,c);
}
