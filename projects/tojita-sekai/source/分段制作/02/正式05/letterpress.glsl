void main(){
 vec2 p=uv*plate;
 portEdge=9.;
 vec3 c=abyss(p);
 float g=.026*dust(floor(p)+mod(floor(f/3.),31.));
 vec4 type=texture(typeMap,uv);
 vec3 typeColor=mix(paper,dark,step(portEdge,0.));
 if(f>=1575.&&f<=1810.)typeColor=paper;
 color=vec4(mix(c,typeColor,type.a)+g,1.);
 clean=vec4(c+g,1.);
}
