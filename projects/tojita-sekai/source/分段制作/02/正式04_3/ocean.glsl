// The vanishing seam touches the leading fingertip. Its rotation is shared with the sea.
vec3 seaView(vec2 p){
 float breath=e(3230.,3505.);
 float scatter=e(3346.,3508.);
 vec2 st=(p-vec2(800.,421.))/vec2(2030.-143.*breath,1141.-80.*breath)+vec2(.465+.069*breath+.018*scatter,.448);
 // Preserve the waterline. Foreshorten the foreground on the tilted approach only.
 st.y=.448+(st.y-.448)*(1.-.287*(1.-e(3287.,3351.)));
 float across=e(3299.,3418.);
 st.x=.465+(st.x-.465)*(1.-.287*across)+.102*across;
 st.y=.448+(st.y-.448)*(1.-.185*across);
 vec2 k=st;
 float dist=sat((st.y-.448)*1.98);
 float t=(f-3223.)*.041;
 float wave=sin(387.*st.y-1.59*t+sin(st.x*14.+t))+.66*sin(162.*st.y-t+st.x*8.);
 float detail=noise(vec2(st.x*81.+t*.96,st.y*481.));
 k.x+=dist*(.0046*wave+.0031*detail+.0187*scatter);
 k.y+=dist*(.0021*wave+.003*detail);
 k.x-=.024*breath*cut(.428,.205,st.y);
 vec3 c=texture(bay,k).rgb;
 float glint=cut(.47,.91,lum(c))*cut(.45,.513,st.y);
 c+=glint*vec3(.171,.114,.081)*(.6+.58*sin(3.4*t+511.*k.y+47.*k.x));
 // A moving band of sun, following the unbroken water, not a parting wave.
 float bandSun=band(p.y-534.-31.*scatter,19.,72.)*cut(1698.,545.,p.x+532.*scatter);
 c+=vec3(.109,.075,.038)*bandSun*scatter;
 return c;
}
float aperture;
vec3 scene(vec2 p){
 aperture=1.;
 float feel=e(3026.,3178.);
 float surge=e(3086.,3157.);
 float take=e(3168.,3217.);
 float tilt=e(3228.,3347.);
 float pass=e(3255.,3356.);
 float fall=e(3205.,3268.);
 float size=315.+267.*feel+22.*take;
 vec2 foot=vec2(463.+235.*feel,684.+117.*feel);
 // Rotate the camera about the point of contact. The crease becomes the horizon.
 vec2 tip=foot+vec2(178.,-615.)*size/956.;
 float roll=-.347+.347*tilt;
 float screenScale=1./(1.-.821*pass);
 vec2 touch=tip+vec2(-1713.,-2.)*pass;
 vec2 q=tip+turn(-.347-roll)*(p-touch)/screenScale;
 vec2 s=turn(-roll)*(p-touch);
 vec2 sea=vec2((p.x-800.)*.87+800.,s.y+421.);
 sea.x=mix(sea.x,p.x,tilt);
 vec3 water=seaView(sea);
 if(f>=3300.)water=portScene(sea,water);
 if(f>=3346.)return water;
 vec2 valley=vec2(.613+.019*feel,.483+.028*feel)+turn(-.123+.17*feel)*(q-plate*.5)/vec2(2367.+97.*feel,1431.-163.*feel);
 vec3 backdrop=texture(organ,valley).rgb;
 vec3 c=mix(backdrop,print(backdrop,vec3(.058,.21,.59),paper),.22);
 vec2 facade=q-vec2(454.,331.);
 // The crescent of the dam closes over the canyon, leaving the inverse of the figure.
 float edge=length((facade-vec2(2248.-2018.*surge,78.))*vec2(.97,1.))-775.-762.*surge;
 vec2 tile=(q-vec2(1117.-805.*feel,391.))*.004;
 float shadow=cut(89.,-539.,edge);
 vec3 enamel=enamelWall(tile,1.,.77);
 vec3 ground=print(enamel,vec3(.014,.042,.194),vec3(.247,.405,.76));
 c=mix(c,mix(enamel,ground,shadow),cut(1.,-1.,edge));
 c=mix(c,paper,band(edge-5.,5.,.91));
 float arc=band(edge+48.,32.,.82);
 vec3 rail=texture(hinge,vec2(.134+q.y*.00067,.54+.0019*(edge+48.))).rgb;
 c=mix(c,rail*vec3(.481,.578,.796),arc);
 float gust=filament(q,vec2(1480.-1922.*feel,417.+134.*sin(feel*pi)),vec2(2157.,233.),-.176);
 c=mix(c,paper,.776*gust*(1.-surge));
 // A level ledge continues to support the boots through the poster transition.
 float ledge=foot.y-q.y;
 float end=foot.x+.168*size;
 float top=ledge-.021*(q.x-foot.x);
 float red=cut(end-.186*size,end-.184*size,q.x);
 float switchInk=e(3113.,3174.);
 if(q.x<end&&top<.04*size){
    vec3 side=stone(q*.93,.22);
    side=mix(side,ground,.71*switchInk);
    side=mix(side,paper,band(top+.056*size,3.,1.12));
    side=mix(side,paper,cut(-.019*size,-.016*size,top));
    side=mix(side,vec3(.998,.374,.481),red*cut(-.115*size,-.112*size,top));
    side=mix(side,ground,cut(-.163*size,-.24*size,top)*switchInk);
    c=side;
 }
 float rim=q.x-end;
 c=mix(c,pale,.08*band(rim,48.,52.)*(1.-surge)*cut(0.,73.,ledge));
 vec2 at=(q-foot)/size;
 float shade=capsule(at,vec2(-.148,.001),vec2(.318,.011));
 c=mix(c,dark,.68*shade);
 // A single ink inversion, swept from the hem up by the light.
 float foldOver=cut(29.,-33.,foot.y-q.y-743.*e(3116.,3177.));
 float lift=e(3127.,3171.)-.54*e(3175.,3228.);
 vec4 girl=chosen(at,lift,.061);
 float split=lum(girl.rgb)/max(.003,girl.a);
 vec3 cutpaper=mix(vec3(.532,.665,.941),paper,.45+.55*cut(.36,.74,split));
 girl.rgb=mix(girl.rgb,cutpaper*girl.a,foldOver*.964);
 c=over(c,girl);
 vec2 t=turn(.347)*(q-tip);
 float lead=e(3122.,3207.);
 float origin=(1.-lead)*1012.;
 float ray=cut(origin-41.,origin+1.,t.x);
 c+=ray*band(t.y,4.,123.)*vec3(.277,.155,.091);
 c=mix(c,vec3(.998,.864,.772),ray*band(t.y,1.85,1.49));
 // Two stout, offset planes reveal one right angle at the edge, then clear the frame.
 float width=fall*398.+1111.*tilt;
 aperture=max(-t.x,abs(t.y)-width);
 float cutEdge=max(abs(t.y)-width-25.,-t.x-25.);
 float corner=box(cutEdge,-24.,0.,.98)*cut(599.,403.,t.x)*fall;
 c=mix(c,vec3(.961,.813,.798),corner*(1.-tilt));
 c=mix(c,water,cut(.38,-.38,aperture)*e(3205.,3212.));
 return c;
}
vec4 marks(vec2 p,vec3 c){
 if(f<3205.||f>3280.)return vec4(0.);
 float flatten=e(3225.,3281.);
 float withdraw=e(3260.,3280.);
 vec2 at=vec2(1217.-36.*flatten,553.+35.*flatten);
 vec2 q=turn(.347*(1.-flatten))*(p-at);
 float d=e(3205.,3215.);
 float a=glyph(4,(q+vec2(236.+68.*(1.-d),133.))/vec2(198.,237.))*d;
 float b=glyph(3,(q+vec2(1.,113.))/vec2(214.,202.))*e(3222.,3231.);
 vec3 color=mix(paper,vec3(.014,.049,.227),cut(.38,-.38,aperture));
 return vec4(color,(a+b)*(1.-withdraw));
}
