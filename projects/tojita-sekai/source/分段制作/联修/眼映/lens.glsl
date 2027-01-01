uniform sampler2D closeInk;
vec3 irisprint(vec3 pigment,vec2 z){
    vec2 d=z-pupil;
    d.x-=.346*d.y;
    float t=arcTime();
    float l=S(9807.,9829.);
    float surge=.5*ease(9759.,9777.)+.64*S(9773.,9799.);
    // A smaller projected city, not a cropped version of the lake. The
    // reflected skyline dies off just before the pale iris and its rim.
    float size=.657+.031*l;
    vec2 r=(d+vec2(.38,1.54))/size;
    float radial=length(r*vec2(1.,.51));
    float iris=(1.-sm(12.1,17.35,radial))*sm(-26.,-19.,r.y+.426*r.x);
    if(iris<.0001)return pigment;
    vec2 lake=turn(.012*t+.45*surge+.28*l)
        *(r+vec2(6.-.072*t+3.8*sin(.082*t),3.4-3.1*surge-4.*sin(.125*t)))
        *vec2(.014,.008);
    lake/=1.+.17*sin(.134*t)+.44*l;
    vec3 echo=texture(city,lake+.5,.58).rgb;
    vec3 skyLight=texture(cloud,.45+lake+vec2(.133*sin(t*.08),.05)).rgb;
    float rr=length(lake)+.013*(echo.g-.5);
    vec3 field=mix(mix(ink,az0,.84),echo,.78);
    field=mix(field,mix(ink,skyLight,.36),1.-sm(.114,.138,rr));
    field+=.48*cyan*edge((rr-.132)*217.,.82)*sm(-.09,.13,lake.x-.64*lake.y);
    vec2 st=vec2(.51+.018*r.x-.10*t,.22+.022*r.y-.21*sin(.246*t));
    vec4 rib=sampleCut(spires,mirrorX(st));
    field=mix(field,mix(ink,paper,rib.g),.54*rib.a);
    float ray=r.y+.43*r.x+32.-73.*ease(9758.,9779.)+62.*S(9793.,9819.);
    field+=vec3(.91,.99,1.)*(.56*exp(-abs(ray)*.52)+.27*exp(-abs(ray-3.)*1.3));
    field+=vec3(.81,1.,1.)*soft(r-vec2(-3.6+.4*l,-11.),vec2(1.76,3.));
    field+=vec3(.15,.36,.37)*soft(r-vec2(.0,20.),vec2(10.,4.5));
    return mix(pigment,field,iris*.82);
}

