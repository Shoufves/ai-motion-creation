#version 330
uniform sampler2D enamel, orchard, pool, stone;
uniform float f;
in vec3 pos,norm,coord;
in float depth;
out vec4 color;
float lum(vec3 v){return dot(v,vec3(.299,.587,.114));}
vec2 fold(vec2 uv){return abs(fract(uv*.5+.5)*2.-1.);}
const vec3 milk=vec3(.998,.976,.933), denim=vec3(.116,.219,.447), mist=vec3(.794,.85,.969);
void main(){
 int m=int(coord.z+.1);
 vec2 uv=coord.xy;
 vec3 n=normalize(norm);
 vec2 q=vec2(pos.x*.31+pos.z*.24,pos.y*.18+pos.z*.051);
 vec3 ceramic=texture(enamel,fold(q+vec2(.24,.43))*vec2(.517,1.)).rgb;
 vec3 city=texture(stone,fold(q*.61)).rgb;
 vec3 textureBase=mix(ceramic,city,.19);
 float grain=lum(textureBase)-.807;
 vec3 shade=mix(vec3(.262,.352,.568),milk,.08+.77*abs(n.y)+.15*abs(n.x)+.27*max(0.,sin(pos.x*1.9+pos.z*.626)));
 float side=.28*max(0.,n.z-.72*n.x)+.18*cos(pos.x*1.06+pos.z*.704);
 vec3 c=shade;
 float whole=.22*pos.x+pos.y-.17*pos.z;
 float shadow=smoothstep(.984,1.026,whole);
 vec3 metal=texture(enamel,vec2(.587,.01)+fold(vec2(uv.x*1.09+.05,uv.y*1.63))*vec2(.398,.98)).rgb;
 if(m==1){ // structural porcelain
    c=mix(c,milk,.17+side*.33)+grain*.57;
    c=mix(c,mist,.2*shadow);
 }else if(m==2){ // glazed white rim
    c=mix(shade,milk,.58)+grain*.39;
 }else if(m==3){ // undercarriage
    c=mix(vec3(.054,.11,.25),shade,.27)+grain*.29;
 }else if(m==4){ // vertical cladding
    float facet=.5+.35*cos(6.28318*uv.x*16.)+.13*sin(6.28318*uv.x*43.);
    c=mix(denim,milk,.17+.46*facet+.17*side+.26*abs(n.y));
    c=mix(c,metal,.27)+grain*.22;
 }else if(m==5){
    c=mix(vec3(.961,.349,.458),vec3(1.,.754,.659),.36*abs(n.y)+.32*side)+grain*.21;
 }else if(m==6){ // pearl and thin cables
    c=mix(mist,milk,.72)+grain*.15;
 }else if(m==7){ // overflow
    float ripple=.45+.42*sin(uv.x*76.+sin(uv.x*138.+uv.y*1.2)+uv.y*31.-f*.193);
    vec3 cloud=texture(pool,fold(vec2(uv.x*.63,uv.y*.6+f*.002)) *vec2(1.,.21)+vec2(0.,.51)).rgb;
    vec2 fall=vec2(.068+uv.x*.053,.738+.241*sin(uv.y*13.3-f*.098+uv.x*.159));
    vec4 river=texture(orchard,fall);
    if(river.a<.11 && sin(uv.x*59.+.32*ripple)<.54)discard;
    c=mix(vec3(.239,.624,.812),milk,ripple*.59+.33*uv.y);
    c=mix(c,cloud,.21);
    c=mix(c,river.rgb/max(.1,river.a),.46*river.a);
 }else if(m==8){ // living crown, trimmed above its original support
    vec4 tree=texture(orchard,vec2(.082+uv.x*.873,.109+uv.y*.306));
    if(tree.a<.46)discard;
    c=mix(tree.rgb/tree.a,vec3(.8,.945,.914),.15);
    c=mix(c,vec3(.149,.273,.487),.24*smoothstep(.52,.99,uv.y));
 }else if(m==9){
    c=mix(metal,denim,.23);
 }else if(m==10){
    vec3 b=texture(pool,vec2(.205,.524)+fold(pos.xz*vec2(.151,.393)+vec2(.04,.0018*f))*vec2(.61,.25)).rgb;
    c=mix(b,vec3(.322,.864,.936),.34);
    c=mix(c,milk,.51*smoothstep(.82,.993,lum(b)));
 }else if(m==11){
    c=mix(milk,textureBase,.52)+.035*sin(2.*pos.z);
    if(pos.z<-.52 && pos.x>1.57)c=vec3(.947,.467,.56);
    c*=1.-.19*smoothstep(.985,.999,fract(pos.z*.67));
    c=mix(c,vec3(.471,.553,.792),.45*step(1.6,pos.z+.33*pos.x)*(1.-step(3.19,pos.z+.33*pos.x)));
 }else if(m==12){
    c=mix(vec3(.136,.25,.55),mist,.38+.27*side+.21*abs(n.y))+.77*grain;
    c=mix(c,city,.46);
 }else if(m==13){
    float rib=.052*sin(uv.x*48.)+.197*pow(abs(uv.x*2.-1.),4.);
    c=mix(vec3(.279,.351,.519),milk,.53+.45*uv.y-rib+.14*side)+grain*.43;
    c=mix(c,milk,.76*smoothstep(.923,.985,uv.y));
 }
 float air=.049+.24*smoothstep(0.,25.,pos.z)+.62*smoothstep(9.,35.,pos.z);
 if(pos.z<5.)air+=.33*smoothstep(2102.,2117.,f)*(1.-smoothstep(2134.,2148.,f))*smoothstep(1.65,2.85,pos.z);
 air+=.08*smoothstep(2135.,2186.,f)+.47*smoothstep(1.,8.2,pos.y)+.42*smoothstep(7.,21.,pos.y);
 vec3 haze=mix(mist,vec3(.986,.857,.83),.38+.26*sin(pos.z*.763+pos.x*.548));
 color=vec4(mix(c,haze,clamp(air,0.,.88)),depth);
}
