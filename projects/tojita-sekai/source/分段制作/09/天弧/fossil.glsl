uniform sampler2D Lunaria,Underside,Vane;
vec4 fossil(){
    vec2 q=uv-.5;
    vec4 c=vec4(0.);
    if(mode==24){
        c=texture(Lunaria,uv);
        float garnet=ss(.146,.426,c.r-c.b)*ss(.13,.32,c.r-c.g);
        vec3 old=c.rgb;
        c.rgb=mix(c.rgb,vec3(.062,.123,.43)+vec3(.47,.51,.55)*sq(lum(old)),garnet*c.a*.91);
        if(n==1)c.rgb=mix(c.rgb,c.a*vec3(.28,.53,.97),.19);
    }
    if(mode==25){
        vec2 t=n==0?uv:vec2(uv.x,1.-uv.y);
        c=texture(Underside,t);
    }
    if(mode==26){
        float field=.17*sin(q.x*6.5+.2)+q.y;
        float t=field+.036*cos(6.*q.x+.1);
        float w=.175*ss(.48,.07,abs(q.x));
        vec3 dust=texture(Perigee,uv).rgb;
        float surface=t-.034*dust.r;
        float tip=max(.00075,fwidth(surface));
        float a=ss(w+tip,w-tip,abs(surface));
        float b=ss(.013,.004,abs(field+w+.108))*ss(.44,.11,abs(q.x));
        vec3 tone=mix(blue,vec3(.57,.79,1.),ss(.31,.89,lum(dust)));
        tone=mix(tone,white,ss(.75,.93,lum(dust)));
        c=vec4(tone*a,a);
        c=mix(c,vec4(n==0?rose:ice,1.),b);
        c=mix(c,vec4(white,1.),ss(.003+tip,.001,abs(t+w))*ss(.48,.27,abs(q.x)));
    }
    if(mode==27){
        vec4 a=texture(Underside,uv);
        vec3 city=texture(Spindle,vec2(.88-.71*uv.x,.65-.93*q.y)).rgb;
        vec3 dusk=mix(night,vec3(.051,.38,.83),.31+.64*lum(a.rgb));
        dusk=mix(dusk,ice,.58*ss(.68,.92,lum(city)));
        c=vec4(mix(dusk,white,ss(.59,.87,lum(a.rgb)))*a.a,a.a);
    }
    if(mode==28){
        float x=q.x+.5;
        float spine=.1*sin(q.x*5.+1.62)*sin(q.x*7.)+.026*sin(q.x*9.1);
        float h=q.y+spine;
        float leg=.287*ss(.48,.08,abs(q.x))*ss(.69,.1,x);
        vec3 crest=texture(Stratum,vec2(x,abs(h)+.238)).rgb;
        float j=lum(crest);
        float band=ss(leg+.013,leg-.011,abs(h-.123*leg*cos(x*125.)));
        float keys=ss(.71,.87,abs(sin(pow(x,.87)*127.+2.*j)));
        float light=ss(.014,.001,abs(h-leg-0.013));
        float wind=ss(.058,.0,abs(h-.11))*ss(.42,.09,abs(q.x));
        float gate=ss(.49,.27,abs(q.x));
        vec3 pigment=mix(night,n==0?ice:rose,j);
        pigment=mix(pigment,white,.29*keys);
        c=vec4(pigment,1.)*band*gate;
        c=mix(c,vec4(ice,1.),wind*.6);
        c=mix(c,vec4(white,1.),light*gate);
        c=mix(c,vec4(rose,1.),ss(.004,.001,abs(h+.036+leg))*gate);
    }
    if(mode==29){
        vec4 a=texture(Lunaria,vec2(uv.x,1.-uv.y));
        c=vec4(mix(mix(rose,ice,a.g),night,.62)*a.a,a.a);
        c.rgb+=ss(.68,.88,a.r)*.31*vec3(.93,.64,.81);
    }
    if(mode==30)c=texture(Vane,vec2(1.-uv.x,uv.y));
    return c*ss(.50,.459,abs(q.x))*ss(.5,.482,abs(q.y))*ss(8.63,4.15,bend.z);
}
