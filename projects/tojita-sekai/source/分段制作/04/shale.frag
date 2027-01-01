#version 330
//common
in vec2 flatpos;
in vec3 W,normal;
in vec4 detail;
out vec4 color;
float line(float x,float a,float b){return 1.-smoothstep(b,b+max(.00001,fwidth(x)),abs(x-a));}
vec3 spot(vec3 t,float x){return mix(t,white,clamp(x,0.,1.));}
vec3 skymap(vec3 d){
    vec2 skypos=vec2(.48+.326*d.x+.033*place.z/120.,.46-.415*d.y);
    if(f>=5053.){
        vec3 drift=d;
        drift.xz=rot(optic.y*.93)*d.xz;
        drift.yz=rot(optic.z*.61)*drift.yz;
        skypos=vec2(.5+.427*drift.x+.041*sin(optic.y*.022),.398-.298*drift.y);
    }
    vec3 p=texture(bay,skypos).rgb;
    float a=texture(litho,vec2(.48+.47*d.x,.94-.87*d.y)).r;
    if(f>=5053.)a=texture(litho,skypos+vec2(.0,.13)).r;
    float w=ramp(-.01,.54,d.y);
    p=mix(p,mix(sky,white,p.r),.57*w);
    if(phase==1){
        p=mix(night,ink,ramp(.25,.45,p.r));
        p=mix(p,sky,ramp(.43,.69,a));
        p=mix(p,pearl,ramp(.7,.78,a));
    }else if(phase==2){
        p=mix(rose,vec3(1.,.74,.87),ramp(.36,.82,p.g));
        p=mix(p,white,ramp(.67,.79,a));
    }else if(phase==3)p=mix(white,pearl,a);
    if(f>=5123.){
        if(phase==2)p=mix(rose,white,ramp(.36,.76,a));
        else if(phase==1)p=mix(night,ink,.21+.52*a);
    }
    return p;
}
vec3 tide(vec3 P, vec3 D){
    float t=distance(P,place.xyz);
    vec4 floor0=texture(foil,P.xz*vec2(.039,.032));
    vec4 facets=texture(foil,P.zx*vec2(.022,.073)+floor0.g*.029);
    vec4 ripples=texture(foil,P.xz*vec2(.25,.119)+.005*floor0.g);
    float h=floor0.r*.39+facets.b*.31+ripples.a*.36;
    vec3 wash=mix(ink,sky,ramp(.22,.671,h));
    wash=mix(wash,cold,ramp(.55,.91,facets.g+h*.21));
    float glint=facets.g*.49+floor0.r*.59+ripples.b*.12;
    wash=mix(wash,white,ramp(.745,.846,glint));
    float flare=P.x+.45*sin(P.z*.22)+.012*P.z;
    float dist=abs(flare+.07*facets.g-.75);
    float light=ramp(1.55,.12,dist+1.3*h);
    wash=mix(wash,mint,light);
    if(phase==1)wash=mix(night,sky,ramp(.34,.82,glint));
    if(phase==2){
        float n=ramp(.42,.62,.69*floor0.b+.31*ripples.r);
        wash=mix(vec3(.894,.078,.432),vec3(1.,.33,.53),n);
        wash=mix(wash,berry,.54*ramp(.46,.137,facets.b));
        glint*=.84;
        float beam=P.x-.57*P.z+.48-(f-4580.)*.64;
        if(abs(beam)<.37+.05*facets.r)wash=white;
        if(beam<-.35&&beam>-.77)wash=mint;
    }
    if(phase==3)wash=mix(ink,mint,ramp(.23,.67,h));
    if(phase>0)wash=mix(wash,white,ramp(.73,.78,glint));
    if(f>=4912.){
        wash=mix(wash,mix(ink,sky,ramp(.36,.75,glint)),.58);
        float x=P.x-action.z;
        float apex=max(.0,x)*(.39+.14*action.y)-abs(P.z);
        float wall=(apex+.21*facets.b+.36*ripples.g);
        wash=mix(wash,night,ramp(-.04,.49,wall)*ramp(-.1,.4,x));
        if(x>0.&&abs(wall-.23)<.184)wash=mix(mint,white,ripples.a);
        if(x>0.&&apex>.1&&glint>.69)wash=mix(ink,mint,ripples.a);
        float trail=abs(P.z+.027*floor0.a+.17*(ripples.b-.5));
        float salt=ramp(.03,.25,x)*ramp(.11,.067,trail)*ramp(.54,.83,glint+.12*ripples.r);
        wash=mix(wash,mix(mint,white,facets.b),salt);
        wash=mix(wash,night,.91*ramp(1.,.0,abs(x+.43)+2.3*abs(P.z)));
        if(f>=5053.&&x>0.){
            float j=wall/(.18+.31*x)+.22*(ripples.r-.51);
            float shock=ramp(.086,.5,j);
            if(j>.02&&j<.68)wash=mix(wash,mix(mint,white,shock),.58*ramp(.22,.52,glint));
            if(j>.56)wash=mix(wash,ink,.6);
            if(abs(j-.83)<.11*glint)wash=mix(white,rose,facets.r);
            if(abs(j-.99)<.04)wash=white;
        }
    }
    return mix(wash,skymap(vec3(D.x,0.,D.z)),ramp(.042,.001,-D.y));
}
vec3 steelwork(){
    float u=detail.x,v=detail.y,tag=detail.z,ordinal=detail.w;
    vec3 n=normalize(normal);
    vec3 d=normalize(W-place.xyz);
    vec3 R=reflect(d,n);
    vec2 uv=vec2(.5+.472*R.x,.52-.45*R.y);
    vec4 grain=texture(foil,vec2(u*1.24,v-.2*u));
    vec3 mirror=texture(bay,uv).rgb;
    float r=texture(city,uv).r;
    float ndot=abs(dot(d,n));
    float beam=ramp(.48,.86,dot(n,vec3(-.56,.41,-.69)));
    float edge=1.-ramp(.017,.32,ndot);
    float signal=R.y+.26*sin(R.z*7.2+ordinal)+.097*grain.g;
    vec3 metal=mix(night,steel,ramp(-.4,.37,signal));
    metal=mix(metal,pearl,ramp(.12,.26,signal));
    metal=mix(metal,white,ramp(.44,.82,signal));
    metal=mix(metal,sky,.84*line(signal,-.42,.064));
    metal=mix(metal,white,line(signal,-.57,.027));
    metal=mix(metal,ink,line(signal,.39,.072));
    vec3 body=mix(vec3(.125,.307,.681),white,ramp(-.79,.42,n.x*.72+n.z*.22+n.y*.67+.16*grain.r));
    body=mix(body,mix(steel,white,r),.23);
    body=mix(body,metal,.11+.36*edge);
    vec3 plate=body;
    float p=abs(v-.5);
    if(tag<.5){
        if(p<.14 || p>.41)plate=metal;
        if(p<.087)plate=mix(night,ink,.22+.36*grain.g);
        plate=mix(plate,night,line(p,.168,.007)+line(p,.371,.003));
        plate=mix(plate,white,line(p,.184,.004));
        if(u>.78&&u<.886&&p>.084)plate=mix(berry,rose,.68+.3*n.x);
        if(u>.89&&u<.9)plate=ink;
        if(u>.951)plate=metal;
    }else if(tag<1.5)plate=metal;
    else if(tag<2.5)plate=mix(deep,steel,ndot<.22?.8:grain.r*.32);
    else if(tag<3.5)plate=mix(berry,rose,.45+.53*n.x+.21*grain.g);
    else if(tag<4.5)plate=mix(white,mint,.48+.37*n.y);
    else if(tag<5.5){
        plate=mix(ink,metal,.26+.4*r);
        if(u>.41&&u<.58)plate=body;
    }
    if(phase==1){
        float l=dot(plate,vec3(.23,.64,.13));
        plate=mix(mix(deep,sky,ramp(.16,.33,l)),mix(mint,white,ramp(.7,.81,l)),ramp(.52,.59,l));
        if(tag>2.5&&tag<3.5)plate=rose;
    }
    if(phase==2){
        float l=dot(plate,vec3(.23,.64,.13));
        plate=mix(night,white,ramp(.54,.61,l));
        if(l>.23&&l<.46)plate=ink;
    }
    if(phase==3){
        float l=dot(plate,vec3(.23,.64,.13));
        plate=mix(night,ink,ramp(.34,.47,l));
        if(l>.74)plate=sky;
        if(tag>2.5&&tag<3.5)plate=rose;
    }
    return mix(plate,skymap(d),.89*ramp(10.,115.,length(place.xyz-W)));
}
void main(){
    if(slab==0){
        vec3 d=view(flatpos);
        vec3 c=skymap(d);
        if(d.y<-.0001){
            float t=-place.y/d.y;
            vec3 w=place.xyz+t*d;
            c=tide(w,d);
        }
        if(f>4624.&&f<4631.){
            float q=ramp(4624.,4632.,f);
            c=mix(c,ink,.93*q*q);
        }
        if(f>=4912.&&phase==1)c=mix(c,ink,.64);
        if(f>=4912.&&phase==3)c=mix(c,pearl,.27);
        color=vec4(c,1.);
        return;
    }
    if(slab==1 && W.y<0.)discard;
    if(slab==2 && W.y>0.)discard;
    vec3 c=steelwork();
    if(slab==2){
        vec3 d=normalize(W-place.xyz);
        vec3 X=place.xyz-d*(place.y/d.y);
        float a=texture(foil,X.xz*vec2(.069,.23)).r;
        c=mix(c,tide(X,d),.38+.575*a);
        c=mix(c,white,ramp(.94,.54,-W.y)*ramp(.57,.92,a));
        if(f>4624.&&f<4631.){
            float q=ramp(4624.,4632.,f);
            float w=ramp(.14,.0,place.y);
            c=mix(c,tide(X,d),w*.73);
            c=mix(c,ink,.93*q*q);
        }
    }
    if(f>4516.&&f<4560.){
        float d=place.z-W.z;
        c=mix(c,cold,.44*ramp(-2.3,-1.,d));
        c=mix(c,white,line(d,-1.4,.23));
    }
    if(phase==3&&f>4586.){
        vec2 pt=(camera(W).xy/camera(W).z)*optic.x+aim.xy;
        float z=pt.y+.68*pt.x-.24*sq(pt.x);
        float idx=f-4587.;
        float echo=z-.48+.043*idx;
        vec2 st=vec2(.44+.17*pt.x,.61-.28*pt.y);
        float light=texture(litho,st).r;
        float bite=echo+.28*light;
        if(bite>-.28&&bite<.54)c=mix(c,mix(ink,white,ramp(.42,.76,light)),.81);
        if(abs(echo-.19)<.011)c=mint;
    }
    color=vec4(c,1.);
}
