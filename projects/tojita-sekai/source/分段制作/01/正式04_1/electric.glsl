// Integrate the shadow through mist. Each slice samples the same transparent
// flower as the foreground, magnified along the ray from the lamp to its heart.
float shadowInAir(vec2 pt,vec2 center,float bow,float scale,float slope){
 float dx=max(0.,pt.x-center.x);
 float shade=0.;
 for(int j=0;j<14;++j){
   float s=(float(j)+.5)/14.;
   float d=max(0.,dx+(s-.5)*(132.+dx*.45));
   float size=scale*(1.+d*.0044);
   vec2 uv=(heart+turn(-bow)*(pt-center-vec2(d,-slope*d))/size)/vec2(1672.,941.);
   float blur=log2((1.+d*.042)/size);
   shade+=inside(uv)*textureLod(printPic,uv,blur).r;
 }
 return shade/14.*cut(-5.,58.,pt.x-center.x);
}

vec3 electricSun(vec2 p,float ink){
 float bow=.021*sin(.122*f)+.084*e(592.,644.)-.158*e(642.,680.);
 vec2 pt=(p-vec2(348.,550.))/(1.12-.119*e(565.,635.)+.059*e(641.,687.))+vec2(348.,550.);
 vec3 base=texture(nightPic,pt/plate).rgb;
 vec3 lampPaint=texture(beamPic,pt/plate).rgb;
 vec2 u=pt-vec2(346.,551.);
 float x=u.x+.067*u.y;
 float d=max(0.,u.x-7.);
 // Feather the patched plate even before the lamp warms up.
 float seam=min(abs(pt.y-622.+.0927*d),abs(pt.y-489.+.668*d));
 seam=min(seam,abs(pt.x-1124.));
 float restore=(1.-cut(2.,48.,seam))*cut(363.,483.,pt.x)*(1.-cut(628.,674.,pt.y));
 vec3 haze=textureLod(nightPic,pt/plate,5.42).rgb;
 base=mix(base,haze+.021*dust(floor(pt)),restore);
 float hot=e(563.,573.);
 float core=1.-cut(.9,1.16,length(vec2(x/9.3,u.y/72.)));
 float bezel=1.-cut(1.01,1.12,length(vec2(x/12.1,u.y/74.)));
 base=mix(base,lampPaint,bezel);
 base=mix(base,vec3(.19,.22,.38),core*(1.-hot)*.91);
 vec3 warm=vec3(1.,.84,.52);
 float front=exp(-abs(x)/61.-pow(abs(u.y)/135.,2.))*hot;
 float metal=cut(.13,.52,base.r)*cut(-139.,-10.,x);
 float rim=metal*(1.-cut(-3.,1.,x))*(1.-cut(101.,121.,abs(u.y)));
 base+=warm*front*(.084+.56*rim);
 base+=vec3(1.,.88,.64)*(.68*core+.52*exp(-abs(x)/15.-pow(abs(u.y)/71.,4.)))*hot;

 float scale=.167;
 vec2 root=vec2(360.4,587.5);
 vec2 center=root+turn(bow)*vec2(381.,-392.)*scale;
 vec4 flower=branch(pt,root,scale,bow);
 float slope=.304-.81*bow+.36*e(641.,675.);
 float shadow=shadowInAir(pt,center,bow,scale,slope);

 // Broad, curved falloff along the throw. The flower is backlit just before the lyric.
 float reach=42.+1700.*e(569.,586.);
 float range=length(vec2(d,u.y*.78));
 float ignite=e(565.,573.)*(1.-cut(.35*reach,1.72*reach+84.,range));
 float axis=u.y+.365*d;
 float halfWidth=58.+.274*d;
 float position=abs(axis)/halfWidth;
 float spread=4.+.031*d;
 float softness=abs(axis)-halfWidth;
 float edge=1.-cut(-spread,spread,softness);
 float halo=exp(-max(0.,softness)/(29.+.083*d));
 float nearSource=exp(-d/365.);
 float depth=cut(0.,1430.,d);
 float mask=cut(-4.,15.,x)*ignite;
 float exposure=mask*(.72*edge+.28*halo);
 // Reuse the snow-cloud brushwork from below the projector instead of a flat white fill.
 vec2 mistUv=vec2(476.+.681*pt.x-.22*(f-565.),700.+.162*(pt.y-432.));
 float cloud=texture(nightPic,mistUv/plate).r-.19;
 float fiber=texture(nightPic,vec2(pt.x,.87*pt.y+7.)/plate).g-.15;
 float grain=dust(floor(pt));
 float ripple=(cloud*.77+fiber*.44+.025*grain)*(.28+.72*depth);
 vec3 air=mix(vec3(1.,.969,.879),vec3(.796,.845,.936),depth)+ripple;
 float light=(.978-.22*depth-.10*position*position)*exposure;
 light+=nearSource*.25*mask*edge;
 light*=1.-shadow*(.58-.19*depth);
 base=mix(base,air,clamp(light,0.,1.));
 base+=warm*(.16*front+.062*mask*nearSource)*halo;

 // Extend the twig down to the snow. Curl in the wind around the rooted foot.
 float t=clamp((pt.y-root.y)/(738.-root.y),0.,1.);
 float stemX=root.x+t*(-89.+t*(301.-175.*t))+bow*51.*t*(1.-t);
 float wire=(1.-cut(.5+.57*t,1.95+.63*t,abs(pt.x-stemX)))*box(pt.y,root.y-1.,738.,.91);
 vec2 work=vec2(pt.x-stemX,pt.y-666.);
 vec2 lower=(vec2(1319.,180.)+turn(1.157)*(work*vec2(.84,1.))/.245)/vec2(1672.,941.);
 vec4 sprig=texture(stemPic,lower)*inside(lower)*box(work.y,-32.,32.,3.);
 sprig*=1.-cut(4.,11.,abs(work.y)-2.25*abs(work.x));
 vec3 inkBlue=mix(dark,vec3(.116,.136,.291),.38+grain*.38);
 vec3 leaf=inkBlue*.63+sprig.rgb*vec3(.22,.24,.31);
 float relight=hot*(1.-cut(598.,674.,pt.y));
 leaf+=vec3(.51,.46,.37)*relight*cut(.28,.61,sprig.g);
 base=mix(base,inkBlue+warm*relight*.085,wire);
 base=mix(base,leaf,sprig.a);
 vec3 pigment=flower.rgb/max(flower.a,.001);
 float pinkArea=cut(.08,.36,pigment.r-pigment.g+.24*(pigment.r-pigment.b))*cut(.45,.89,pigment.r);
 float stamen=cut(.08,.33,pigment.g-pigment.b);
 vec3 rose=vec3(1.,.29,.45)+vec3(.085,.315,.18)*(pigment.g-.56)*3.;
 rose=mix(rose,vec3(1.,.673,.052),stamen);
 vec2 offset=turn(-bow)*(pt-root)/scale;
 vec2 uv=(offset+vec2(150.,938.))/vec2(1672.,941.);
 float border=1.-textureLod(stemPic,uv-vec2(.007,-.003),3.2).a;
 pigment=mix(pigment,rose,pinkArea*.75);
 pigment+=warm*border*.51*hot;
 pigment*=.43+.57*hot;
 base=mix(base,pigment,flower.a);
 float exit=cut(0.,29.,1480.*e(647.,682.)-pt.x+181.);
 if(f>=578.)base=mix(base,dark,ink*(1.-exit));
 return base;
}
