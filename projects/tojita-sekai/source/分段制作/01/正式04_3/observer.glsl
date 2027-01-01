 vec2 v=(p-vec2(641.,760.))*(700./106.)+vec2(358.,735.);
 vec2 st=v/vec2(560.,800.);
 vec4 girl=texture(girlPic,st)*inside(st);
 float feet=textureLod(girlPic,vec2(st.x,722./800.),4.5).a;
 float foot=feet*(1.-cut(0.,1.8,abs(p.y-759.48)));
 float ground=1.-cut(.0,1.,length((p-vec2(638.,759.7))/vec2(16.,2.)));
 rgb=mix(rgb,dark,.28*ground+.46*foot);
 float burn=cut(0.,24.,365.*(e(868.,888.)-e(937.,955.))-p.x+434.-.37*(p.y-609.));
 vec3 silhouette=mix(dark,paper,cut(.27,.66,shape));
 silhouette=mix(silhouette,vec3(.38,.52,.79),.58*(1.-cut(.04,.34,lum(girl.rgb))));
 // A cool reflected plane in the hair keeps its mass readable against white cloud.
 // Sample inside the premultiplied matte: no separate halo on the sky.
 vec3 tint=girl.rgb/max(girl.a,.00392);
 float pale=cut(.54,.79,lum(tint))*(1.-cut(680.,694.,p.y));
 float tilt=v.y+.42*min(0.,v.x-357.)+.0011*(v.x-357.)*(v.x-357.);
 float underside=cut(64.,151.,tilt);
 float brightSky=cut(.46,.90,lum(rgb));
 vec3 whiteSide=mix(vec3(1.,.986,.985),vec3(.805,.836,.915),brightSky);
 vec3 blueSide=mix(vec3(.792,.814,.92),vec3(.51,.552,.716),brightSky);
 vec3 porcelain=mix(whiteSide,blueSide,underside);
 tint=mix(tint,porcelain,.91*pale);
 float lower=cut(704.,742.,p.y);
 tint=mix(tint,vec3(.12,.19,.41),.085-.05*pale+.24*lower);
 girl.rgb=mix(tint,rgb,.056+.025*lower)*girl.a;
 girl.rgb=mix(girl.rgb,silhouette*girl.a,burn);
 rgb=over(rgb,girl);
