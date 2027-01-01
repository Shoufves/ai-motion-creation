uniform sampler2D Abutment,Headland,Counter,Whitecaps,Vane;
vec4 inert(){
    vec2 p=(uv-.5)*sz*2.;
    vec4 k=vec4(0.);
    float upper=1.-step(.5,uv.y);
    float side=n==0?upper:1.-upper;
    float reach=ss(1.7,1.32,abs(p.x))*ss(.99,.86,abs(p.y));
    if(mode==13){
        vec3 base=texture(WideLoam,uv).rgb;
        float q=abs(p.y+.282*p.x-.069*p.x*p.x);
        float dash=ss(.85,.54,q+.05*cos(7.*p.x));
        float r=length(vec2(p.x*.895,p.y*1.13));
        float hole=ss(.46,1.35,s)*ss(.91,.982,lum(base));
        return vec4(base,1.)*reach*ss(1.38,1.13,r)*mix(1.,dash,ss(.18,1.4,s))*(1.-hole)*ss(6.1,2.6,s);
    }
    if(mode==14)return texture(Abutment,uv)*side*ss(6.58,3.32,s);
    if(mode==15){
        bool first=uv.y<.42 || (uv.y<.573&&uv.x>.495);
        return texture(Headland,uv)*float(first==(n==0))*ss(6.75,3.16,s);
    }
    if(mode==16)return texture(Counter,uv)*reach*side*ss(5.5,3.36,s);
    if(mode==17){
        vec4 g=texture(Whitecaps,uv);
        float foot=abs(p.y-.47*sign(p.x)-.19*p.x);
        return g*ss(1.61,.51,s)*ss(.74,.20,foot*ss(.3,1.3,s));
    }
    if(mode==18)return texture(WideBloom,uv)*side*ss(5.6,3.46,s);
    if(mode==19)return texture(Vane,uv)*ss(8.84,4.77,bend.z);
    if(mode==20){
        vec2 v=vec2(.5+.51*(uv.x-.5),.759+.43*(uv.y-.5));
        v=(v-.5)*mat2(.62,-.785,.785,.62)+vec2(.253,.103);
        v=vec2(.36,.729)+mat2(.65,.76,-.76,.65)*((uv-.5)*vec2(.61,.30));
        vec4 a=texture(Abutment,v);
        a.rgb=mix(a.rgb,mix(vec3(.96,.22,.44),vec3(.025,.107,.49),ss(.1,.57,a.g))*a.a,.31);
        k=a*ss(7.2,3.56,bend.z);
    }
    if(mode==21){
        vec4 c=texture(WideBloom,vec2(.503+.477*uv.x,.02+.479*uv.y));
        k=c*ss(5.8,3.9,bend.z);
    }
    if(mode==22){
        vec2 v=vec2(.502,.756)+mat2(.31,.95,-.95,.31)*((uv-.5)*vec2(.56,.32));
        vec4 c=texture(Headland,v);
        k=c*ss(6.82,3.14,bend.z);
    }
    if(mode==23){
        vec2 v=vec2(.979,.96)-uv*vec2(.966,.92);
        vec4 a=texture(Vane,v);
        vec3 land=texture(Fjords,v).rgb;
        vec3 col=mix(vec3(.015,.058,.24),mix(blue,ice,ss(.33,.84,land.b)),.18+.34*lum(a.rgb));
        col=mix(col,white,ss(.22,.4,a.b-a.r));
        col=mix(col,rose,ss(.22,.4,a.r-a.b));
        k=vec4(col*a.a,a.a)*ss(6.68,4.32,bend.z);
    }
    return k*ss(.5,.454,abs(uv.y-.5))*ss(.5,.453,abs(uv.x-.5));
}
