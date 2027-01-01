#version 330
//ink
in vec2 plane;
uniform vec4 fold,rim;
out vec4 color;
void main(){
    vec2 p=spin(-aim.z)*(plane-aim.xy);
    float r=length(p),a=atan(p.y,p.x);
    float z=.009*clock.x;
    vec2 uv=vec2(.48,.49)+spin(.21*z)*p*vec2(.235,.326)/(1.+.21*z);
    vec4 wood=texture(foil,p*vec2(.23,1.61)+z*.22);
    float t=texture(cloud,uv+.025*wood.r).r;
    float paper=texture(foil,plane*.394).g;
    float haze=.064*wood.b+.85*t+.13*paper;
    vec2 ab=vec2(.8*log(max(.06,r))-.95*z,a*2.39);
    vec4 grain=texture(foil,ab*vec2(.17,.61));
    float k=abs(p.y-.19+.43*p.x-.23*p.x*p.x-.31*t+.091*wood.g);
    float fresh=exp(-k*2.8);
    float spur=pow(sat(.67*grain.g+.23*grain.r+.21*grain.b),3.)*.73;
    float corona=exp(-1.55*r);
    vec3 col=mix(midnight,cobalt,sat(.95*fresh+.79*haze+.57*corona+spur-.4));
    col=mix(col,mix(jade,mint,haze),smoothstep(.68,.98,fresh+.7*haze+spur-.49)*.75);
    col+=.39*silk*spur*corona+.13*cherry*haze;
    if(fresh+1.42*haze>1.79 && grain.a>.42) col=mix(silk,ice,haze);
    if(mode==1) {
        float mark=floor(clock.w+.35);
        vec3 dye=(mark==2.||mark>=4.)?poppy:mint;
        float u=abs(p.y-.035*p.x*p.x);
        float h=1.-smoothstep(.02,.057,u+.056*wood.r-.47);
        if(mark==0.||mark==3.)col=mix(silk,ice,1.-.8*haze);
        else col=mix(ink,cobalt,.3+.58*t+.19*grain.g);
        if(h>.5)col=mix(dye,ice,smoothstep(.36,.51,haze)*.91);
        if(u<.016+.024*grain.b)col=ice;
    }
    if(mode>=4){
        vec2 q=spin(.07+.41*fold.w)*p;
        float d=q.y+.31*sin(q.x*2.06-1.22+.036*clock.x);
        float moon=length(q-vec2(1.2,-2.84)+vec2(.33*fold.w,1.19*fold.w))-2.41;
        float cloud0=texture(cloud,vec2(.49,.66)+p*vec2(.26,-.42)+.11*wood.r).r;
        float stip=.51*grain.r+.32*wood.a+.26*cloud0;
        float haze0=1.-smoothstep(-.3,.93,abs(d)+.34*stip);
        col=mix(midnight,ink,.6*stip+.82*haze0);
        col=mix(col,cobalt,smoothstep(.27,.72,cloud0*.69+stip*.26+haze0*.24));
        col=mix(col,silk,smoothstep(.46,.9,cloud0*.62+stip*.28));
        if(mode==6){
            vec3 cap=mix(silk,ice,.64+.34*wood.r);
            if(moon<.01+.061*stip)col=cap;
            if(moon<-.05)col=mix(mint,silk,smoothstep(.35,.79,stip));
            if(moon<-.061)col=mix(cap,silk,smoothstep(.46,.99,cloud0));
            if(moon<-.28&&cloud0>.52)col=ice;
            if(abs(moon+.25)<.008)col=cobalt;
            if(abs(moon-.083)<.005)col=cherry;
        }
    }
    color=vec4(col+.06*(paper-.5),1.);
}
