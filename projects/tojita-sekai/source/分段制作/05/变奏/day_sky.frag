#version 330
//ink
uniform vec4 fold,rim;
in vec2 plane;
out vec4 color;
void main(){
    vec2 p=spin(-aim.z)*(plane-aim.xy);
    float r=length(p);
    float z=.009*clock.x;
    vec2 uv=vec2(.48,.49)+spin(.21*z)*p*vec2(.235,.326)/(1.+.21*z);
    vec4 wood=texture(foil,p*vec2(.23,1.61)+z*.22);
    float t=texture(cloud,uv+.025*wood.r).r;
    vec4 stone=texture(marble,.49+.2*p);
    float paper=texture(foil,plane*.394).g;
    float haze=.064*wood.b+.85*t+.13*paper;
    float k=abs(p.y-.19+.43*p.x-.23*p.x*p.x-.31*t+.091*wood.g);
    vec3 field=mix(silk,ice,.44+.54*wood.g);
    vec3 col=mix(midnight,cobalt,sat(.95*exp(-k*2.8)+.79*haze+.57*exp(-1.55*r)-.32));
    if(mode==0){
        col=mix(col,field,.92*smoothstep(.47,1.54,r+.45*t));
    }else if(mode==1){
        float mark=floor(clock.w+.35);
        float u=abs(p.y-.035*p.x*p.x);
        col=field;
        if(u<.32-.065*wood.r)col=mix(silk,ice,t);
        if(u<.136+.028*wood.g)col=mark==2.||mark==4.?cherry:mint;
        if(u<.066+.037*wood.b)col=ice;
    }else if(mode==2||mode==3){
        col=mix(field,col,1.-smoothstep(.04,.68,k-.08*clock.y));
        if(mode==3)col=mix(field,silk,.63*t);
    }else{
        vec2 q=spin(.07+.41*fold.w)*p;
        float arc=q.y+.31*sin(q.x*2.06-1.22+.036*clock.x);
        float moon=length(q-vec2(1.2,-2.84)+vec2(.33*fold.w,1.19*fold.w))-2.41;
        float cloud0=texture(cloud,vec2(.49,.66)+p*vec2(.26,-.42)+.11*wood.r).r;
        float stip=.51*stone.r+.32*wood.a+.26*cloud0;
        float rim0=abs(arc)+.37*stip;
        col=mix(mix(ink,cobalt,.91*stip),field,smoothstep(.24,.71,rim0));
        if(mode==6){
            if(moon<.01+.061*stip)col=mix(silk,ice,.64+.34*wood.r);
            if(moon<-.08)col=mix(mint,silk,smoothstep(.35,.79,stip));
            if(moon<-.14)col=mix(ice,silk,smoothstep(.46,.99,cloud0));
            if(moon<-.28&&cloud0>.52)col=ice;
            if(abs(moon+.25)<.008)col=cobalt;
        }
    }
    color=vec4(col+.042*(paper-.5),1.);
}
