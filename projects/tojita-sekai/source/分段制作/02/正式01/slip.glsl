// The flaw has a fixed material coordinate on the projected cloud.
float joint(float y){
 return 1160.-.35*(y-200.)-.75*clamp(y-241.,0.,68.)+.13*clamp(y-314.,0.,132.);
}
vec3 slip(vec2 p,vec3 rgb){
 float d=p.x-joint(p.y);
 float torn=smoothstep(30.,248.,p.y)*(1.-smoothstep(321.,565.,p.y));
 float rise=e(1048.,1087.)-.78*e(1087.,1108.)+1.3*e(1111.,1158.);
 float w=torn*rise;
 vec2 q=p+vec2(-4.,-25.)*w;
 vec3 c=texture(skyPic,q/plate).rgb;
 vec3 layer=mix(c,mix(vec3(.071,.194,.52),paper,lum(c)),.41);
 rgb=mix(rgb,layer,cut(-1.,1.,d)*(1.-cut(110.,309.,d)));
 rgb=mix(rgb,vec3(.03,.095,.47),w*.52*box(d,-.3,5.*w,.8));
 rgb=mix(rgb,vec3(.006,.516,.943),.87*box(d,1.,1.+2.8*w,.8)*min(w,1.));
 return rgb;
}
