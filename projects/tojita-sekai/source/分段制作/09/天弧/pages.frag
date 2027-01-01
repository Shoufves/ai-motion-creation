uniform sampler2D WideLoam,WideBloom,WideCoves;
uniform int mode,n;
uniform vec3 bend;
uniform float s;
uniform sampler2D Scion,Fjords;
float lineAt(float x,float y,float width){
    float d=abs(x-y);
    return 1.-ss(width,width+max(.0007,.78*fwidth(x-y)),d);
}
vec4 cutline(vec3 pigment,float a){return vec4(pigment,1.)*clamp(a,0.,1.);}
vec4 varnish(vec4 c,vec4 b){return c*(1.-b.a)+b;}
vec4 contour(vec2 p){
    vec2 uv0=.5+vec2(.927*p.x,p.y*.78);
    vec3 land=texture(Fjords,uv0).rgb;
    float t=ss(-.5,-.23,p.x)*ss(.5,.22,p.x);
    float y=p.y-.072*sin(9.*p.x+.72);
    float l=lum(land);
    float intercept=.11*t*(.79+.57*sin(8.*p.x-.6));
    float body=ss(intercept+.007,intercept-.007,abs(y)+.047*(l-.62));
    vec3 dye=mix(night,mix(vec3(.044,.23,.65),ice,ss(.34,.72,l)),ss(.07,.55,l));
    dye=mix(dye,white,ss(.65,.81,l));
    if(n==1)dye=mix(mix(blue,night,.51),mix(white,rose,.18),ss(.48,.69,l));
    vec4 a=cutline(dye,body);
    float trim=lineAt(y,intercept*.69,.005);
    a=varnish(a,cutline(n==0?rose:ice,trim*t));
    for(int i=0;i<4;i++){
        float k=float(i);
        float arc=.015+.085*sin(4.*p.x-.26*k)-(.11+k*.01)*t;
        a=varnish(a,cutline(i==2?ice:white,t*lineAt(y,arc,.0017)));
    }
    return a*ss(.5,.47,abs(p.x))*ss(.5,.4,abs(p.y));
}
vec4 discharge(vec2 p){
    float base=p.y+.012*sin(p.x*17.)+.11*sin(p.x*4.);
    float x=p.x+.055*base;
    float taper=ss(.5,.24,abs(x));
    float rise=.11+.13*sin(7.5*x+.5);
    vec3 a=texture(Stratum,uv).rgb;
    float nib=.3+.71*pow(.5+.5*cos(280.*x+9.*sin(x*48.)),3.);
    float glow=.62*exp(-abs(base)*18.)+ss(.0,.02,-base)*ss(-rise,.0,base)*.28*nib;
    vec3 color=mix(vec3(.23,.82,.94),white,ss(.19,.86,a.g));
    vec4 ink=cutline(color,taper*glow);
    for(int i=0;i<6;i++){
        float k=float(i);
        float split=pow(max(0.,.25-p.x+.033*k),1.53);
        float br=.038*(.67*k-1.)*sin(9.*p.x+.13*k)-split*.065*k;
        float v=lineAt(base,br,i==1?.006:.001);
        ink=varnish(ink,cutline(i==4?rose:i==0?ice:white,taper*v));
    }
    return ink*ss(.47,.347,abs(p.y))*ss(.48,.345,abs(p.x));
}
vec4 chart(vec2 p){
    float t=ss(.5,.32,abs(p.x));
    float d=p.y+.14*sin(5.*p.x+1.8);
    float surf=.024+(.5-.5*cos(7.*p.x+1.3))*.17;
    vec2 u0=rot(.19)*p+vec2(.52,.6);
    vec3 light=texture(Stratum,ping(u0)).rgb;
    vec3 thin=texture(Fjords,ping(u0*1.7)).rgb;
    float k=lum(light);
    float grain=.028*(lum(thin)-.46);
    float cut=abs(d)+grain-.02*k;
    float span=surf*t;
    vec3 dye=mix(vec3(.033,.109,.36),blue,ss(.15,.91,k));
    dye=mix(dye,ice,.68*ss(.44,.76,lum(thin)));
    dye=mix(dye,white,ss(.66,.75,k));
    vec4 c=cutline(dye,ss(span+.001,span-.002,cut)*t);
    c=varnish(c,cutline(rose,t*lineAt(d,span*.84,.006)));
    c=varnish(c,cutline(white,t*lineAt(d,span+grain+.053,.0019)));
    c=varnish(c,cutline(ice,t*lineAt(d,-span-.031,.003)));
    return c*ss(.49,.425,abs(p.y));
}
in float zEye;
void main(){
    vec4 outInk=vec4(0.);
    vec2 p=(uv-.5)*sz*2.;
    if(mode<3){
        float bar=abs(p.y+.35*p.x+.042*p.x*p.x);
        float seal=ss(.96,.86,bar+.022*cos(p.x*11.))*ss(1.49,1.24,abs(p.x))*ss(.999,.96,abs(p.y));
        if(mode==0){
            vec3 page=texture(WideLoam,uv).rgb;
            float b=ss(.75,.97,lum(page));
            float rim=ss(.68,.59,bar+.047*sin(p.x*7.)+.04*sin(p.y*25.));
            float outer=ss(1.36,1.14,length(p*vec2(.97,1.16))+.027*sin(p.y*25.));
            float opaque=mix(seal,outer*mix(1.,rim,b),ss(.14,1.26,s));
            float hole=ss(.53,.94,s)*ss(.92,.985,lum(page));
            outInk=vec4(page,1.)*opaque*ss(4.55,2.1,s)*(1.-hole);
        }else if(mode==1){
            outInk=texture(WideCoves,uv);
            float hole=ss(.47,.96,s)*ss(.31,.88,lum(outInk.rgb));
            outInk*=seal*ss(5.3,2.82,s)*(1.-hole);
        }else{
            outInk=texture(WideBloom,uv)*ss(6.3,3.3,s);
        }
    }else if(mode==3){
        outInk=texture(LastDe,uv)*ss(1.34,.66,s);
    }else if(mode==4){
        outInk=texture(Scion,uv)*ss(6.2,3.92,bend.z);
    }else if(mode==5){
        vec2 q=vec2(uv.x,.25+.5*float(n)+(uv.y-.5)*.46);
        vec3 m=texture(Flurry,q).rgb;
        float a=ss(.04,.65,lum(m))*ss(.46,.29,abs(uv.y-.5));
        outInk=cutline(mix(ice,white,.75),a*.82*ss(4.8,2.12,bend.z));
    }else if(mode==6){
        outInk=contour(uv-.5)*ss(6.75,3.35,bend.z);
    }else if(mode==7){
        outInk=chart(uv-.5)*ss(6.5,3.14,bend.z);
    }else if(mode==8){
        vec2 v=uv-.5;
        outInk=texture(Spindle,uv)*ss(.5,.37,abs(v.x))*ss(5.78,3.54,bend.z);
    }else if(mode==9){
        outInk=discharge(uv-.5)*ss(7.,4.6,bend.z)*ss(.24,.425,uv.x);
    }else if(mode==10){
        vec2 q=vec2(uv.x,1.-uv.y);
        float gate=ss(.5,.28,abs(uv.x-.5));
        vec3 a=texture(Stratum,q).rgb;
        outInk=texture(Scion,q);
        outInk.rgb=mix(outInk.rgb,mix(ice,white,ss(.45,.79,a.b))*outInk.a,.53);
        outInk*=ss(5.32,3.73,bend.z)*gate;
    }else if(mode==11){
        float ang=float(n);
        outInk=spinning(uv-.5,.19*sin(bend.z+.42*ang),ang*2.064+.78*bend.z,n%3+1)*ss(5.4,2.38,bend.z);
    }
    if(mode==12){
        vec4 sandstone=texture(Banks,uv);
        vec3 mineral=mix(vec3(.029,.056,.19),blue,ss(.27,.61,sandstone.g));
        vec3 relief=mix(mineral,mix(white,ice,.24),ss(.69,.78,sandstone.b));
        outInk=vec4(mix(relief*sandstone.a,sandstone.rgb,ss(2.1,3.12,bend.z)*.8),sandstone.a);
    }
    pixel=outInk*ss(.007,.038,zEye);
}
