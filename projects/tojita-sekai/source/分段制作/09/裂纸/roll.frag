uniform vec3 load0;
vec2 tintWind(vec2 p){return vec2(-.021,.008)*ss(10781.,10952.,f)+vec2(.009,.005)*ss(10797.,10962.,f)*sin(6.*p.yx+vec2(.92,.0));}
in vec2 paintXY;
in vec3 world;
in float fadeaway;
in float rip;
in float turning;
void main(){
    float a=uv.x,b=uv.y;
    float k=load0.z;
    vec2 sky=paintXY;
    sky.x-=.129*sky.y;
    sky.y*=1.06;
    vec2 sample0=vec2(.442,.573)+rot(-.28)*sky*vec2(.134,.212);
    sample0+=tintWind(sample0);
    vec3 grain=texture(Stratum,ping(sample0)).rgb;
    vec3 ink=texture(Nebula,ping(.61+sky*.216)).rgb;
    float scuff=hash(floor(uv*vec2(1751.,481.)));
    float notch=.956+.033*sin(23.*a+k)+.016*cos(81.*a)-.021*scuff+.18*rip;
    if(k<.5)notch-=.028*sin(5.*a)+.027*sin(18.*a);
    if(b>notch)discard;
    vec3 face=mix(grain,white,.048);
    float bend=sin(turning);
    float shadow=ss(.03,.73,b);
    float relief=.44+.68*(1.-sq(bend))+.104*b;
    face*=relief;
    vec3 reverse=mix(vec3(.169,.276,.494),vec3(.992,.975,.912),ss(-.14,.94,-cos(turning)));
    reverse=mix(reverse,ink,.107*ss(.92,.026,b));
    reverse=mix(reverse,grain,.25+.053*sin(2.87*k));
    float wash=ss(1.06,2.06,turning);
    vec3 c=mix(face,reverse,wash);
    // Raw pulp appears only across the return fold. The blue face remains printed.
    float f0=b-.685-.128*a;
    float under=ss(.965,2.16,turning);
    float reflect=ss(.18,.0,abs(b-.62-.11*a));
    float whiteFold=ss(-.001,.003,f0);
    if(k<.5){
        float cloud=ss(.14,.89,lum(grain));
        vec3 cobalt=mix(vec3(.021,.092,.343),vec3(.117,.457,.89),cloud);
        vec3 dye=mix(cobalt,grain,ss(.23,.802,cloud));
        dye=mix(dye,vec3(.976,.965,.921),.118*reflect+.066*under);
        vec3 raw=mix(vec3(.74,.816,.921),vec3(.99,.963,.902),ss(-.04,.223,f0));
        raw=mix(raw,grain,.18);
        c=dye*(.96-.21*pow(sin(turning),2.));
        c=mix(c,raw,whiteFold*under);
        c=mix(c,vec3(.956,.984,.982),ss(.012,.001,abs(f0))*under);
        c*=.9+.117*ss(.0,.24,b);
    }else{
        c=mix(c,grain,.50+.16*sin(6.*b));
        c+=.059*ss(.28,.0,abs(turning-2.63));
    }
    c=mix(c,vec3(.975,.96,.91),ss(.017,.0,notch-b));
    c*=.945+.061*ss(.04,.46,b);
    c+=.037*(scuff-.5);
    pixel=vec4(c,1.);
}
