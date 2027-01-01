uniform sampler2D Choir;
float feather(float d){
    return 1.-smoothstep(-max(fwidth(d)*.6,.0008),max(fwidth(d)*.6,.0008),d);
}
vec4 laminate(vec4 pigment){
    if(mode==31){
        vec2 q=uv;
        float y0=.59+1.1*(q.x-.34)*(q.x-.34)-.25*(q.x-.3);
        vec2 page=vec2((q.x-.084)/.593,(q.y-y0)/.45+.5);
        float cut=ss(.46,.31,abs(q.x-.369))*ss(.47,.38,abs(page.y-.5));
        vec4 arch=plate(Choir,vec2(.991-.98*page.x,page.y));
        float border=ss(.506,.437,abs(page.x-.5))*ss(.5,.428,abs(page.y-.5));
        float u=page.x-.5;
        float fold=page.y-.32-.53*sq(u+.16);
        float h=ss(.44,.35,abs(page.x-.5));
        float vein=feather(abs(fold)-(.004+.005*h))*h;
        float slot=feather(.328-page.y+.102*u)*ss(.45,.356,abs(q.x-.32));
        float pull=ss(10148.,10161.,f-3.*page.y);
        float k=pull*cut*border;
        vec3 indigo=palette(lum(arch.rgb),night,lapis,vec3(.16,.611,.82),china);
        float window=arch.a*slot*k;
        if(n<3){
            // The arch keeps a negative of its towers when the white faience separates.
            vec4 body=pigment;
            body.rgb=mix(body.rgb,pigment.a*mix(lapis,china,.57*lum(body.rgb)),.83*window);
            body*=1.-.83*k*(1.-arch.a)*slot;
            return body;
        }
        float facing=(page.x-.5)*.78+.043*(f-10165.)-.51*float(n-3);
        float gleam=ss(.155,.0,abs(facing));
        vec3 etch=mix(indigo,china,.1+.85*gleam);
        float tread=mezz(page*vec2(192.,81.),.34);
        if(n==3){
            float clear=ss(10160.,10176.,f);
            float a=window*mix(pigment.a,1.,clear);
            etch=mix(etch,lapis,.23*tread*(1.-gleam));
            return vec4(etch,1.)*a;
        }
        float crest=feather(abs(fold+.018)-.003)*h;
        float bridge=feather(abs(fold-.18)-.018*h)*h;
        float key=ss(.35,.11,abs(fold))*arch.a*ss(.51,.43,page.y);
        float a=max(max(vein,crest),max(bridge,key))*k;
        return vec4(mix(mix(china,ice,vein),rose,bridge),1.)*a;
    }
    if(mode==24 && n!=1){
        vec2 q=(uv-vec2(.403,.265))*vec2(3.99,2.735);
        float r=length(q);
        float split=q.x+.245*q.y+.236*sin(q.y*3.1);
        float channel=q.y-.16*sin(q.x*3.)+.24*q.x*q.x-.065;
        float dia=ss(.013,.138,abs(split))*ss(.01,.098,abs(channel));
        float cloud=lum(texture(Perigee,ping(uv*1.96)).rgb);
        float open=ss(10424.,10440.,f-1.78*r);
        float window=feather(r-.966+.054*(cloud-.53))*dia;
        if(n<3){
            pigment.rgb=mix(pigment.rgb,blue*pigment.a,open*.82*window);
            return pigment*(1.-open*.81*window);
        }
        float side=step(0.,split);
        float pair=step(0.,channel);
        float show=float(int(side+2.*pair+.01)==n-3)*open;
        float shard=ss(.43,.39,abs(abs(channel)-.35)-.18*abs(q.x));
        float pillar=ss(.64,.09,abs(split));
        float sky=lum(texture(Perigee,ping(uv*2.4+vec2(.175,.25))).rgb);
        float a=abs(channel);
        vec4 city=plate(Spindle,vec2(.485+.43*q.x,.709-.97*a));
        vec3 shell=palette(lum(pigment.rgb)+.09*(sky-.37),night,vec3(.055,.195,.577),vec3(.37,.67,.965),china);
        vec3 relic=mix(lapis,china,ss(.22,.74,lum(city.rgb)));
        float t=ss(10433.,10466.,f+.6*q.y);
        shell=mix(shell,mix(china,ice,sky),.51*t*ss(.76,.99,r));
        shell=mix(shell,relic,city.a*t);
        float etch=ss(.036,.009,abs(a-.084-.06*sq(split)));
        float wire=ss(.008,.001,abs(split-.105*sign(split)));
        float vein=ss(.34,.122,a)*abs(sin(183.*a+13.*q.x+cloud))*ss(.5,.71,r);
        shell=mix(shell,mix(rose,china,pair),max(.91*etch,.58*wire)+.33*vein);
        shell=mix(shell,china,.67*ss(.225,.0,abs(.074*(f-10460.)+q.y+q.x*.6)));
        float voids=ss(.07,.025,abs(a-.295+.122*split))*pillar*shard;
        return vec4(shell,1.)*window*show*(1.-t*voids);
    }
    return pigment;
}
