#version 330
//sky05
//paper
in vec3 sampleAt,world;
flat in vec4 notes;
uniform vec4 wave,ride;
uniform int layer,page;
uniform sampler2D city,forest;
out vec4 color;
void main(){
    vec2 p=sampleAt.xy;
    float face=floor(p.x*12.+.001);
    vec3 norm=normalize(cross(dFdx(world),dFdy(world)));
    float n=dot(norm,normalize(vec3(-.46,.21,-.72)));
    vec2 uv=vec2(.03,.04)+p*vec2(.84,.87)+notes.xy*.05;
    vec4 etch=texture(city,uv);
    vec4 v=texture(foil,p*.94+notes.xy);
    vec4 stone=texture(paint,p+v.gr*.15);
    vec4 fil=texture(filament,p*.41+notes.xy);
    float shade=etch.g*.32+v.r*.31+.21*fil.a+.21*stone.g+.17*abs(n);
    float ridge=sin(284.*p.x+.5*fil.g);
    float q=p.y+.081*(stone.r-.38);
    float bevel=abs(fract(p.x*12.)-.5);
    float lit=.26+.39*shade+.24*n+.066*sin(5.*face);
    vec3 edge=notes.z>.61?signal:copper;
    vec3 col=chalk(lit);
    if(abs(n)<.46&&q<.8)col=glacier(lit-.21);
    if(face<4.&&n<.22)col=mix(blue,dusk,shade);
    if(ridge>.57&&q<.69&&shade>.44)col=mix(col,milk,.32);
    float notch=p.y+.16*abs(p.x-.5)+.11*notes.z;
    if(q>.37&&q<.8&&etch.r>.72)col=mix(col,Prussian,.47);
    if(notch>.811&&notch<.824&&notes.y>.64)col=edge;
    if(q>.73&&notes.y<.48&&face<5.)col=mix(col,blue,.83);
    if(shade>.75)col=mix(col,ice,.76);
    if(etch.r<.32&&p.y>.21&&p.y<.74&&v.b<.67)col=mix(col,Prussian,.28);
    if(bevel>.462&&abs(n)<.74)col=milk;
    if(q>.794&&notes.y>.21)col=mix(col,milk,.51);
    if(layer==1&&notes.y>.85)col=Prussian;
    if(layer==2&&page<2&&q>.65)col=ice;
    if(page==3&&abs(n)>.51)col=mix(col,milk,.71);
    color=vec4(mix(col,fog,.83*ss(11.,41.,world.z)),1.);
}
