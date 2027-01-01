#version 330
//sky05
//paper
in vec3 loc;
flat in vec3 info;
uniform sampler2D frost;
uniform vec4 ride;
uniform int page;
out vec4 color;
float saw(float x){return 2.*abs(fract(x)-.5);}
void main(){
    vec2 p=loc.xy;
    float a=info.y,b=info.z;
    float x=p.x+.17*(p.y-.57)*(.5-b);
    vec4 wood=texture(paint,p*vec2(1.8,1.37)+info.yz);
    vec4 h=texture(foil,(p+vec2(.19,b))*vec2(2.3,.84));
    vec4 chip=texture(filament,p*vec2(2.3,.71)+.46*info.yz);
    float k=x*8.7+b;
    float bed=p.y-(.57-.18*sq(ride.y));
    float bank=bed-.102+(.029+.051*b)*saw(k)+.012*saw(k*2.6+a)+.022*(wood.g-.38);
    float off=mod(info.x,4.)<2.?-1.:1.;
    vec2 uv=vec2((p.x-.49-off*(.052+.03*a+.066*step(.5,b)))*3.74+bed*.37*off+.49,bed/(.126+.11*a+.048*b)+.917);
    vec4 v=texture(frost,uv);
    bool vine=v.a>.4&&max(abs(uv.x-.5),abs(uv.y-.5))<.498&&bank<.06;
    if(bank<0.&&!vine)discard;
    float l=.37*wood.a+.41*h.g+.26*chip.b+.16*h.b;
    vec3 trim=mod(info.x,3.)>.5?copper:signal;
    vec3 c=chalk(l-.13);
    if(bank>.078&&a>.42)c=glacier(.24+.34*l+.17*chip.g);
    if(bank>.028&&bank<.05+.03*chip.r)c=trim;
    if(saw(33.*x)>.82)c=mix(c,Prussian,.16);
    if(bank<.023)c=ice;
    if(vine)c=lith(v.r*.7+v.g*.18,Prussian,blue,trim,milk);
    color=vec4(mix(c,fog,.86*ss(12.,37.,loc.z)),1.);
}
