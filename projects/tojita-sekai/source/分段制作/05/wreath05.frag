#version 330
//sky05
uniform sampler2D bank,crest;
uniform vec4 ride;
in vec3 sampleAt;
flat in vec3 style;
out vec4 color;
void main(){
    vec2 p=sampleAt.xy;
    vec4 fibre=texture(paint,p*.44+style.xy);
    p+=.026*(fibre.rb-.5);
    vec4 g=texture(paint,p*vec2(.97,.71)+style.xy*.7);
    vec4 a=style.y<.33?texture(crest,p):style.z<.44?texture(bank,p):texture(cloud,p);
    float k=min(min(p.x,1.-p.x),min(p.y,1.-p.y));
    if(a.a*ss(.0,.175,k+.17*(g.g-.62))<.43||k<.001)discard;
    float y=sampleAt.z;
    float chisel=a.r*.64+.17*g.r+.18*g.b+.21*g.a;
    float vapour=.31*a.g+.45*a.r+.02+.127*(g.g-.5);
    float light=.166*ss(.49,.88,chisel)+.043*(g.b-.41);
    float q=ss(26.,60.,y);
    vec3 c=lith(.19+.67*vapour+light,blue,vec3(.164,.368,.847),vec3(.56,.857,1.),ice);
    vec3 p2=style.z>.76?orchid(chisel):beryl(chisel);
    c=mix(c,p2,.35*ss(.36,.78,vapour));
    c=mix(c,ice,ss(.827,.972,vapour));
    c=mix(c,vec3(.127,.538,.937),q*.426);
    c=mix(c,blue,ss(46.,84.,y)*.81);
    if(chisel>.81)c+=vec3(.044,.026,.012);
    color=vec4(c,1.);
}
