uniform float side;
uniform sampler2D Yonder;
uniform vec3 loc,last;
in vec3 wet;
in float pressure;
void main(){
    float u=uv.x,v=uv.y;
    float rough=(scatter(vec2(v*64.,u*39.))-.5)*.036+(scatter(vec2(9.*v,21.*u))-.5)*.075;
    float d=.875-abs(u+.121*sin(v*13.+side))+.071*cos(u*13.+v*11.);
    float end=.81+.152*cos(3.6*u-.67*side)-v;
    float edge=min(d,end*2.8)+rough;
    if(edge<-.03)discard;

    vec2 p=mix(wet.xy,vec2(side*(2.45*u+.78*v),10.86*v),ss(.01,.245,v));
    vec3 wet0=imprint(p);
    float q=u+.22+.12*v+.118*sin(v*10.);
    float crest=ss(-.027,.006,q);
    vec3 brushed=imprint(vec2(1.36*u,6.73*v)+vec2(.49,.24));
    vec3 dark=mix(blue,brushed,ss(.23,.69,lum(brushed)));
    vec3 white0=mix(vec3(.997,.967,.891),wet0,.106+.116*v);
    vec3 c=mix(white0,dark,crest);
    c=mix(wet0,c,ss(.0,.14,v));
    float flip=ss(10817.,10883.,f+.24*side+v*33.)*ss(-.92,-.288,q+.47*sin(11.*v-.019*f));
    vec3 back=vec3(.917,.94,.97)*(.869+.12*ss(-.07,.23,q))+.017*(scatter(vec2(u*124.,v*231.))-.5);
    c=mix(c,back,flip*.93);
    c*=.87+.108*cos(9.4*v+.49*u);
    c=mix(c,china,ss(.072,.003,edge));
    c=mix(c,white,penline(q,.016)*(.81-.55*flip));
    float thin=ss(.08,.28,v)*ss(.038,.002,abs(q+.08))*(1.-.87*flip);
    c=mix(c,side<0.?rose:ice,thin*.76);
    c=mix(c,china,.023*scatter(uv*vec2(700.,900.)));
    c*=.96+.038*abs(sin(12.*u+.66))*ss(.24,.86,v);
    float dim=ss(108.,207.,last.z-loc.z-v*(side<0.?161.:143.));
    if(dim>.992)discard;
    pixel=vec4(mix(c,texture(Yonder,gl_FragCoord.xy/vec2(textureSize(Yonder,0))).rgb,dim),1.);
}
