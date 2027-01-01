#version 330
//common
uniform sampler2D film,osier,cliffs;
uniform vec4 nearby;
void main(){
    float t=nearby.x,sg=nearby.y,w=nearby.z;
    float u=pos.x+3.54-t*7.42;
    float h=sg*pos.y;
    float reach=h-.17-.24*u*u+.31*u;
    vec2 uv=vec2((u+1.82)*.234,1.-reach*.72);
    vec3 base=texture(film,pos*vec2(.28125,.5)+.5).rgb;
    vec4 foam=texture(osier,uv);
    float town=texture(cliffs,mirror(vec2(.34*u-t,.29+reach))).r;
    vec3 lip=sg<0.?aqua:rose;
    vec3 ink=engraved(.72*foam.r+.29*town,indigo,blue,ice);
    float edge0=reach-.21*w-.083*(town-.3)+.033*fleck(uv*4.);
    ink=mix(ink,lip,band(edge0,.053));
    ink=mix(ink,chalk,band(edge0,.013));
    float layer=edge(edge0+.05)*smoothstep(.0,.38,h);
    layer=max(layer,foam.a*edge(reach)*edge(h-.07));
    page(mix(base,ink,layer));
}
