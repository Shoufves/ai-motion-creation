if(mode==260.||mode==261.){
    if(f<8841.||f>8896.)discard;
    vec2 p=tc;
    float j=dye.x;
    float rad=length(p);
    float rise=smoothstep(8841.,8846.,f),go=smoothstep(8862.45,8870.,f);
    vec2 stamp=vec2(.494,.496)+.5*p*vec2(1.,-1.);
    vec3 pet=texture(floret,stamp).rgb;
    float r=rad;
    vec3 black=mix(indigo,blue,.316);
    float dots=inkdots(tc*92.,.22);
    if(mode==260.){
        float slit=pow(sqrt(abs(p.x))+.84*sqrt(abs(p.y)),2.);
        float unseal=smoothstep(8862.24,8867.7,f);
        if(r>1.46*rise||pet.g<.51||slit<.039+.43*unseal||max(abs(p.x),abs(p.y))>=1.)discard;
        float off=smoothstep(-.065,.065,(f-8845.)*.24-r+.14*sin(3.*p.x-6.*p.y));
        vec3 tint=mix(jade,cherry,step(0.,p.y+.26*p.x));
        vec3 raised=mix(black,blue,.18+.42*pet.b+.29*pat);
        vec3 contour=mix(raised,tint,.94*rim(pet.b-.032,.053));
        vec3 positive=mix(milk,contour,pet.r);
        vec3 negative=mix(black,milk,pet.r);
        float verso=smoothstep(.015,.082,go*.95-.23*cos(j)-r*.86)*step(.1,sin(j*2.3));
        c=mix(negative,positive,off*(1.-verso));
        c=mix(c,tint,.26*dots*smoothstep(.57,1.,r));
        float heart=length(p*vec2(1.,1.14))+.019*sin(9.*atan(p.y,p.x));
        vec3 pollen=mix(black,tint,pet.r);
        pollen=mix(pollen,milk,rim(slit-.094,.009));
        c=mix(c,pollen,step(heart,.235*smoothstep(8846.,8853.,f)));
    }else{
        float on=smoothstep(8848.+2.*j,8852.+1.62*j,f);
        vec2 co=vec2(.5+.5*p.x,.5-.5*p.y);
        vec3 blade=texture(samara,co).rgb;
        if(blade.g<.54||co.x>on*1.35-.12)discard;
        vec3 dye1=mix(jade,cherry,mod(j,2.));
        vec3 wood=mix(black,mix(blue,dye1,.59+.26*dots),step(2.1,j));
        c=mix(milk,wood,blade.r);
        c=mix(c,dye1,rim(blade.b-.02,.056));
        if(j>2.5)c=mix(c,milk,.10*pat);
    }
}
