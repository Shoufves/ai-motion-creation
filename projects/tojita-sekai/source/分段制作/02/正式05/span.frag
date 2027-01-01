#version 330
in vec3 P,N,T;
in float depth;
uniform float f;
uniform sampler2D stone,bank,wood,lichen,court;
out vec4 ink;
float lum(vec3 c){return dot(c,vec3(.299,.587,.114));}
vec2 fold(vec2 x){return abs(fract(.5+.5*x)*2.-1.);}
float band(float z,float w){return 1.-smoothstep(.73*w,w,abs(z));}
void main(){
  vec3 n=normalize(N);
  int kind=int(T.z+.002);
  vec2 q=abs(n.y)>.73?P.xz:abs(n.z)>.67?P.xy:P.zy;
  vec3 glaze=texture(stone,vec2(.03,.02)+.474*fold(.205*q)).rgb;
  vec3 chip=texture(bank,.113+.71*fold(q*vec2(.23,.058))).rgb;
  float crack=texture(bank,.225+.631*fold(q*vec2(1.55,.159))).r;
  vec3 fresco=texture(court,.073+.852*fold(q*vec2(.107,.049))).rgb;
  float paint=(lum(glaze)-.932)+.33*(lum(chip)-.578)+.009*crack;
  vec3 pearl=vec3(.977,.969,.932),inkBlue=vec3(.021,.057,.237);
  float lit=clamp(.11+.66*abs(n.y)+.29*abs(n.z)+.078*n.x,0.,1.);
  vec3 c=mix(inkBlue,pearl,lit);
  float a=clamp(.32+.28*abs(n.z)-.121*abs(n.y)+.32*paint,0.,1.);
  if(kind==1)c=mix(inkBlue,vec3(.32,.47,.722),lit);
  if(kind==2)c=mix(vec3(.106,.223,.47),vec3(.769,.834,.922),lit);
  if(kind==3)c=mix(vec3(.447,.545,.769),pearl,.45+.48*lit);
  if(kind==4)c=mix(inkBlue,vec3(.284,.397,.66),a)+.205*(fresco-.435);
  if(kind==5)c=mix(vec3(.406,.116,.266),vec3(1.,.501,.555),.48+.51*lit);
  if(kind==6)c=mix(vec3(.089,.16,.321),glaze,.29+.67*lit);
  if(kind==7)c=mix(vec3(.113,.154,.372),vec3(.99,.937,.83),clamp(.14+.746*lit+.131*n.x+.123*n.z,0.,1.));
  if(kind==8){
    vec3 channel=texture(stone,.542+.451*fold(q*.693)).rgb;
    c=mix(vec3(.03,.06,.21),channel,.55);
  }
  if(kind==9||kind==10){
    vec4 green=texture(lichen,vec2(.117+.644*T.x,.111+.326*T.y));
    if(green.a<.43)discard;
    c=mix(green.rgb,vec3(.163,.289,.349),kind==9?.53:.40);
    if(green.r>green.g*1.02)c=mix(c,vec3(.96,.693,.707),.58);
  }
  if(kind==11||kind==12){
    float fringe=texture(wood,.17+.71*fold(T.xy*vec2(2.8,.67))).r;
    float tear=sin(28.*T.x+3.*T.z);
    if(T.y>.868+.11*tear+.079*fringe)discard;
    float l=sin(8.*T.x+.55*sin(T.y*17.-.21*f)+1.98*T.y);
    c=mix(vec3(.17,.304,.538),vec3(.772,.856,.953),.42+.29*l+.32*fringe);
    if(kind==12||abs(T.y-.23)<.04||abs(T.x-.10)<.041)c=mix(vec3(.506,.47,.488),vec3(.924,.849,.732),.6+.28*l);
  }
  c+=.196*paint+.046*(crack-.5);
  float layer=smoothstep(4.,21.,P.y);
  float fog=.77*smoothstep(9.,36.,depth)+.29*layer;
  vec3 air=mix(vec3(.178,.308,.628),vec3(.65,.736,.88),layer);
  c=mix(c,air,clamp(fog,0.,.87));
  ink=vec4(c,1.);
}
