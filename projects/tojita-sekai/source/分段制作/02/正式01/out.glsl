void main(){
 vec2 p=uv*plate;
 vec3 c=paper;
 if(f<1259.)c=rift(p);
 else if(f<1329.)c=shaft(p);
 else if(f<1400.)c=glance(p);
 else if(f<1493.)c=shoes(p);
 else if(f<1575.)c=stride(p);
 else if(f<1645.)c=emptyPlatform(p);
 else if(f<1751.)c=mirrorGarden(p);
 else if(f<1962.)c=junction(p);
 else if(f<2075.)c=through(p);
 else if(f<2158.)c=invert(p);
 else if(f<2313.)c=city(p);
 else if(f<2434.)c=well(p);
 else if(f<2559.)c=openBlue(p);
 else if(f<2664.)c=memory(p);
 else if(f<2739.)c=closeBlue(p);
 else if(f<2874.)c=corridor(p);
 else if(f<2992.)c=otherEye(p);
 else if(f<3120.)c=mirrorWalk(p);
 else if(f<3261.)c=exitSign(p);
 else c=ocean(p);
 float g=.029*dust(floor(p)+mod(floor(f/3.),31.));
 ink=texture(typeMap,uv);
 clean=vec4(c+g,1.);
 color=vec4(mix(c,ink.rgb,ink.a)+g,1.);
}
