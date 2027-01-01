// Back to front: rack, moving jack, flexible lines, eccentric joint, fairing.
// x=0 borders the real sky. A single throw drives all travel on each side.
const vec3 cellar=vec3(.022,.046,.174);
const vec3 petrol=vec3(.071,.14,.35);
const vec3 alloy=vec3(.321,.445,.714);
const vec3 pearl=vec3(.756,.842,.984);
const vec3 apricot=vec3(.997,.728,.625);
float wrapY(float y,float w){return mod(y+.5*w,w)-.5*w;}
float bladeMask(float x,float w,float pin){
 return 1.-cut(w-pin,w+pin,abs(x));
}
vec3 barrel(vec3 back,float d,float size,float pin,float shine){
 float t=clamp(d/size,-1.,1.);
 float bright=.38-.108*t+.29*sqrt(max(0.,1.-t*t));
 bright+=.33*bladeMask(t+.42,.071,.095)-.29*bladeMask(t-.28,.157,.088);
 bright+=.13*bladeMask(t-.67,.052,.093);
 vec3 face=mix(petrol,pearl,bright*shine);
 face=mix(face,cellar,cut(.847,1.,abs(t))*.94);
 back=mix(back,cellar,bladeMask(d-2.*pin,size+pin,pin)*.79);
 return mix(back,face,bladeMask(d,size,pin));
}
vec3 lockPin(vec3 base,vec2 k,float span,float pin,float turnAngle,float gem){
 vec2 pt=k/vec2(.79,1.);
 float d=length(pt)/span;
 float rim=pin/span;
 float shade=clamp(.45-dot(pt,vec2(.44,.31))/span,.06,1.);
 vec3 bronze=mix(petrol,pearl,shade);
 vec3 face=mix(cellar,bronze,.73);
 face=mix(face,mix(petrol,pearl,1.-shade),bladeMask(d-.867,.075,rim));
 face=mix(face,cellar,bladeMask(d,.738,rim));
 face=mix(face,mix(pearl,petrol,shade),bladeMask(d-.617,.043,rim));
 vec2 notch=turn(turnAngle)*pt/span;
 face=mix(face,mix(alloy,pearl,.68),bladeMask(d-.453,.101,rim));
 face=mix(face,cellar,box(abs(notch.x),.25,.59,rim)*bladeMask(notch.y,.102,rim));
 face=mix(face,mix(pearl,apricot,gem),bladeMask(d,.198,rim));
 base=mix(base,cellar,bladeMask(length(pt-vec2(1.6,3.6)),span+1.,pin)*.96);
 return mix(base,face,bladeMask(d,1.,rim));
}
vec3 clutch(vec3 outside,float faceX,float width,float y,float side,float sun,float patina,
            float travel,float push,float spin){
 float reveal=cut(12.,42.,width);
 if(reveal<.0001 || faceX< -13. || faceX>width+5.)return outside;
 float k=108./max(13.,width);
 float x=faceX*k;
 float pin=clamp(k*.79,.66,2.6);
 float lit=sat(.45-.23*side+.24*sun+.09*patina+.134*spin);
 float skew=.071*side+.078*push-.126*spin;
 float throwDir=side*(81.*travel+26.*push-11.*spin);
 float w=y+skew*(x-54.);
 float j=w+.34*throwDir;
 float depth=.5+.5*sin(.018*y+side);
 vec3 bone=mix(alloy,pearl,.22+.66*lit);
 vec3 shade=mix(petrol,alloy,.20+.19*lit);
 vec3 well=mix(cellar,shade,.118+.21*depth);
 vec3 c=well;
 // A keyed inner rail with an angled, staggered return on the opposite blade.
 float teeth=wrapY(j-throwDir,13.);
 float toothX=6.8+1.1*cut(1.7,4.8,abs(teeth));
 float rack=box(x,toothX,19.,pin)*bladeMask(teeth,4.74,.86);
 c=mix(c,shade,rack);
 c=mix(c,bone,rack*bladeMask(x-toothX-1.,1.19,pin)*.72);
 c=mix(c,mix(shade,bone,.31),box(x,16.,20.,pin));
 c=mix(c,pearl,bladeMask(x-17.2,.65,pin)*.8);
 c=mix(c,bone,box(x,0.,4.7,pin)*.84);
 c=mix(c,paper,bladeMask(x-1.2,.84,pin)*(.63+.33*lit));
 // A polished piston slides inside its sleeve; the collars meet the body at different depths.
 float shaft=34.+4.6*side*push-3.7*spin;
 float orbit=wrapY(j+side*39.,438.);
 float rod=wrapY(j-throwDir+side*51.,438.);
 float collar=abs(orbit);
 c=barrel(c,x-shaft,7.12,pin,.91);
 c=mix(c,well,bladeMask(x-shaft,6.9,pin)*bladeMask(rod-112.,2.6,.89)*.78);
 float channel=cut(27.,31.,collar)*(1.-cut(154.,157.,collar));
 float iron=13.2+bladeMask(collar-144.,9.,1.)*2.8;
 vec3 sheath=barrel(c,x-shaft,iron,pin,.57+.26*lit);
 float vent=box(x,shaft-9.,shaft+3.6,pin)*box(collar,39.,108.,.98);
 sheath=mix(sheath,well,vent*.76);
 sheath=mix(sheath,bone,vent*bladeMask(wrapY(collar+x*.21,7.9),1.49,.82)*.76);
 sheath=mix(sheath,cellar,bladeMask(collar-137.,1.73,.87)*bladeMask(x-shaft,iron,pin));
 sheath=mix(sheath,mix(pearl,apricot,.39),bladeMask(collar-151.,1.8,.87)*bladeMask(x-shaft,iron,pin));
 c=mix(c,sheath,channel);
 // Service loom follows a shallow arc around the locking arm.
 float level=wrapY(w+side*107.,453.);
 float route=.5+.5*cos(level*.01387);
 float harness=66.-13.*route-4.9*push+4.1*spin;
 c=barrel(c,x-harness,3.18,pin,.87);
 c=barrel(c,x-harness-8.5,2.72,pin,.68);
 c=barrel(c,x-harness-15.7,1.97,pin,.91);
 c=barrel(c,x-87.,4.78,pin,.47);
 float clip=bladeMask(wrapY(level+49.,113.25),5.1,.87)*box(x,harness-4.,97.,pin);
 c=mix(c,shade,clip);
 c=mix(c,bone,clip*bladeMask(wrapY(level+52.,113.25),1.,.73));
 // The articulated arm has a recessed triangular throat and an eccentric lock.
 float anchor=side>0.?52.:-61.;
 float Y=wrapY(w+anchor+12.*push-9.*spin,421.);
 float swing=side*(.18+.71*travel+.24*push-.107*spin);
 vec2 pivot=vec2(45.+11.*cos(swing),14.*sin(swing));
 vec2 rel=vec2(x,Y)-pivot;
 float shoulder=abs(rel.y+.58*side*rel.x);
 float span=16.+.29*abs(rel.x);
 float arm=box(x,9.,106.,pin)*bladeMask(shoulder,span,pin);
 c=mix(c,cellar,box(x,8.,106.,pin)*bladeMask(shoulder-3.,span+3.,pin)*.94);
 c=mix(c,mix(shade,bone,.49),arm);
 c=mix(c,bone,arm*bladeMask(shoulder-span+2.9,2.6,pin));
 c=mix(c,petrol,arm*bladeMask(shoulder,span*.44,pin));
 c=mix(c,alloy,arm*bladeMask(shoulder,1.32,pin));
 c=lockPin(c,rel,26.3,pin,swing*2.6,.76*sun+.51);
 c=lockPin(c,rel-vec2(-33.,19.14*side),8.7,pin,-swing,.27);
 // Ivory fairings cover the rear edge. Chamfers break at actual couplings.
 float fin=95.-11.*cut(76.,39.,abs(Y))-7.*cut(171.,198.,abs(Y));
 float stepY=wrapY(Y+37.,140.33);
 fin+=5.*cut(65.,70.16,abs(stepY));
 float cover=cut(fin-pin,fin+pin,x);
 c=mix(c,well,.76*cut(fin-5.-pin,fin-5.+pin,x));
 c=mix(c,mix(shade,bone,.37+.36*patina),cover);
 c=mix(c,bone,bladeMask(x-fin-1.62,1.03,pin));
 c=mix(c,cellar,cover*bladeMask(stepY+66.,1.54,.93));
 c=mix(c,pearl,cover*bladeMask(stepY+63.,.86,.8));
 c=mix(c,petrol,cover*bladeMask(x-fin-6.8,1.7,pin)*bladeMask(stepY,29.,.9));
 c=mix(c,mix(apricot,pearl,lit),cover*bladeMask(x-fin-6.8,1.23,pin)*box(stepY,-27.,-15.,.82));
 // The eastern inspection cover is lit first. Its cutout exposes the
 // couplings at different times, leaving unequal silhouettes.
 float modY=w+34.*push-7.*travel;
 float slot=wrapY(modY+61.,519.);
 if(side<0.){
   float entrance=abs(x-52.)+.226*max(abs(slot)-78.,0.);
   entrance+=.49*max(abs(slot)-140.,0.);
   float cavity=bladeMask(entrance,28.,pin)*bladeMask(slot,174.,.9);
   float seam=wrapY(modY+41.,259.5);
   float frontX=10.+7.*cut(14.,22.,abs(seam));
   float front=box(x,frontX,100.,pin);
   c=mix(c,cellar,front*bladeMask(entrance-25.,4.,pin)*.63);
   float shin=.62+.23*patina+.084*sin(.017*modY)+.066*sun;
   vec3 skin=mix(alloy,pearl,shin);
   skin=mix(skin,shade,.61*box(x,83.,99.,pin));
   skin=mix(skin,bone,bladeMask(x-89.,1.44,pin));
   skin=mix(skin,pearl,bladeMask(x-frontX-2.,2.2,pin));
   skin=mix(skin,shade,bladeMask(entrance-30.,2.,pin));
   skin=mix(skin,alloy,box(x,frontX+8.,frontX+15.,pin)*bladeMask(slot,153.,.96));
   skin=mix(skin,pearl,bladeMask(seam+3.,1.8,.98));
   skin=mix(skin,petrol,bladeMask(seam,1.,.97));
   float catchY=seam+54.-.17*x;
   skin=mix(skin,shade,box(x,26.,69.,pin)*bladeMask(catchY,6.5,.92));
   skin=mix(skin,bone,box(x,29.,66.,pin)*bladeMask(catchY-1.,2.4,.87));
   skin=mix(skin,petrol,bladeMask(x-80.,2.3,pin)*bladeMask(seam-27.,12.,.87));
   skin=mix(skin,mix(apricot,paper,.39),bladeMask(x-80.,1.27,pin)*box(seam,18.,29.,.89));
   c=mix(c,skin,front*(1.-cavity));
 }else{
   float skirt=wrapY(modY-191.,653.);
   float ledge=clamp(42.+.6*max(0.,abs(skirt+42.)-118.),39.,108.);
   float over=box(x,ledge,101.,pin);
   vec3 shell=mix(shade,bone,.29+.28*patina-.14*cos(.104*x));
   shell=mix(shell,petrol,box(x,ledge+6.,ledge+9.,pin));
   shell=mix(shell,bone,bladeMask(x-ledge-1.,1.8,pin));
   shell=mix(shell,shade,bladeMask(x-81.,4.,pin)*bladeMask(skirt+64.,46.,.94));
   shell=mix(shell,pearl,bladeMask(x-81.,1.3,pin)*bladeMask(skirt+82.,15.,.86));
   shell=mix(shell,cellar,bladeMask(skirt+.28*x+29.,1.4,.92));
   c=mix(c,shell,over);
 }
 c*=.878+.114*patina+.056*lit+.068*sun;
 c=mix(c,side>0.?vec3(.151,.207,.409):vec3(.483,.601,.884),.187+.049*depth);
 float reflected=exp(-pow(abs(w-202.+449.*travel+109.*push)/172.,2.));
 c+=vec3(.082,.066,.036)*reflected*lit;
 c+=vec3(.032,.049,.087)*sun+.024*(patina-.5);
 c+=vec3(.141,.071,.038)*sun*cut(58.,1.,x);
 float gate=box(faceX,0.,width,.81);
 return mix(outside,c,gate*reveal);
}
