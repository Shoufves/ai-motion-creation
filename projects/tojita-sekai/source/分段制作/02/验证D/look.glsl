// Eyeline, chin, clavicle, lengths of hair, separate response clocks.
// The same profile and wind are sampled at the first step.
vec2 act(vec2 q,float run){
 float look=e(1423.,1442.)-.285*e(1475.,1499.)-.48*e(1514.,1539.)+.48*e(1540.,1567.);
 float brace=e(1441.,1468.)-.69*e(1472.,1502.);
 float loose=e(1425.,1459.)-e(1459.,1498.);
 float punch=e(1474.,1493.);
 float shoulder=cut(685.,260.,q.y);
 q.x-=shoulder*(21.*brace+32.*punch);
 q.y+=shoulder*12.*brace;
 float turnHead=.326*look+.041*brace;
 float head=cut(367.,273.,q.y)*cut(295.,555.,q.x);
 q=turn(turnHead*head)*(q-vec2(618.,296.))+vec2(618.,296.);
 float w=cut(614.,123.,q.x)*cut(647.,426.,q.y);
 float velocity=sin(.095*f+.011*q.x+.0031*q.y);
 q.y+=w*(32.*velocity+21.*sin(f*.028+.001*q.x+.014*q.y)-106.*loose+52.*punch);
 q.x+=w*(13.*velocity-79.*loose);
 float hem=cut(589.,871.,q.y)*cut(934.,872.,q.y)*cut(574.,356.,q.x);
 q.x+=hem*(19.*velocity-63.*(e(1416.,1445.)-e(1453.,1493.)));
 q.y+=hem*(12.*sin(.139*f+.016*q.x)-32.*loose);
 vec2 g=q-vec2(731.,217.);
 float mask=band(g.x,8.,6.)*band(g.y-2.,5.,5.);
 float glance=e(1418.,1430.)-.5*e(1472.,1486.);
 q+=vec2(-1.85,3.37)*mask*glance;
 return q;
}
vec3 portrait(vec2 p){
 float phase=r(1414.,1493.);
 float head=e(1426.,1456.);
 float shift=e(1472.,1494.);
 vec2 anchor=vec2(794.-183.*head+19.*shift,463.+44.*head);
 float zoom=1.27+.099*sin(phase*3.1416);
 vec2 q=(p-anchor)/zoom+vec2(616.,310.);
 vec2 wall=vec2(.666,.256)+(p-vec2(890.,340.))/vec2(2808.,1921.)+vec2(.036*phase,.101*head);
 vec3 air=enamel(wall*plate);
 vec3 sea=texture(bowl,(uv+vec2(.01+.07*phase,.012))*.904).rgb;
 vec3 c=mix(air,sea,cut(529.,789.,p.y+.118*p.x-123.*phase));
 float shade=p.x+.24*p.y-1409.+341.*e(1414.,1466.);
 c=mix(c,mix(vec3(.053,.102,.321),vec3(.19,.286,.582),lum(c)),.71*cut(-514.,58.,-shade));
 float skyLight=box(shade,0.,513.,1.);
 vec3 air2=airD(p,1.);
 c=mix(c,air2,skyLight);
 c=mix(c,vec3(.106,.192,.444),max(box(shade,-67.,-3.,1.),box(shade,512.,568.,1.)));
 c=mix(c,paper,band(shade+2.,1.44,1.1));
 float curlBack=brush(turn(.357)*(p-vec2(-461.+phase*2270.,748.-527.*phase)),vec2(1442.,206.),118.,80.);
 c=mix(c,paper,curlBack*.73);
 vec2 pos=act(q,0.);
 vec4 drawing=crop(turnPic,pos/vec2(1024.,1536.));
 vec3 art=drawing.rgb/max(.003,drawing.a);
 float silver=cut(736.,340.,pos.y)*cut(.677,.962,lum(art));
 art=mix(art,vec3(.912,.941,1.),.18*silver);
 float hit=cut(28.,-24.,882.-pos.x-.217*pos.y-706.*e(1436.,1476.));
 vec3 blue=mix(vec3(.039,.046,.197),vec3(.798,.843,.995),lum(art));
 art=mix(art,blue,.57*(1.-hit));
 art+=.035*hit;
 c=mix(c,art,drawing.a);
 vec2 trail=turn(.2)*(p-vec2(-524.+phase*3192.,1034.-447.*phase));
 c=mix(c,paper,brush(trail,vec2(947.,246.),-85.,55.)*.84);
 return c;
}
