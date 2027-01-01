// A fractured impression, then six impressions running ahead of the light.
// uv is the final frame (top row first); these marks do not go through the
// shutter on the distant wall a second time.
if((f>=8968.&&f<=8990.)||(f>=9126.&&f<9149.)){
    vec3 deep=vec3(.009,.038,.206), ink=vec3(.07,.19,.62);
    vec3 snow=vec3(1.,.995,.959), sea=vec3(.11,.969,.863), petal=vec3(1.,.112,.37);
    vec2 wh=vec2(1.777778,1.);
    if(f<9000.){
        // Registration fails at three pressure peaks. The missing wedge shows
        // the original passing world, displaced in the opposite direction.
        float a=smoothstep(8968.,8971.4,f);
        float run=max(0.,f-8982.);
        float hit=exp(-abs(f-8971.)*.88)+exp(-abs(f-8978.)*.96)+.8*exp(-abs(f-8983.));
        float rev=step(8977.8,f);
        vec2 anchor=vec2(.79-.026*a+.009*run*run,.443-.008*(f-8970.)-.004*run*run);
        vec2 p=(uv-anchor)*wh;
        p=mat2(.927,.375,-.375,.927)*p;
        float lane=p.y-.13*abs(p.x+.095)+.024*step(.043,p.x)
                   +.013*step(.017,p.x)*step(p.x,.029)-.028*step(.225,p.x)
                   +.009*step(-.153,p.x)-.012*step(-.106,p.x);
        float slice=lane>.088?1.:(lane<-.054?-1.:0.);
        float parts=(.025+.043*hit+.013*rev+.004*run*run);
        float lateral=slice==0.?-1.3:(slice<0.?1.1:.24);
        vec2 d=vec2(lateral*parts,slice*.33*parts);
        vec2 xy=p+d;
        xy.y-=.17*xy.x*slice+.085*xy.x*rev;
        float R=.263*a+.01*hit+.031*rev+.0036*(f-8970.);
        if(R>.01&&uv.x>.50){
            vec2 sc=vec2(.52,.47)+xy*vec2(.51,.465)/R;
            float edge=min(lane+.054,.088-lane);
            float gap=min(abs(lane+.054),abs(lane-.088));
            float tear=xy.x-.62*xy.y;
            float filmStep=(.019+.017*hit)*sign(.08-xy.y);
            vec2 split=vec2(filmStep,.011);
            vec3 plate=textureLod(floret,sc,1.2).rgb;
            vec3 magenta=textureLod(floret,sc+split,1.2).rgb;
            vec3 mint=textureLod(floret,sc-1.24*split,1.2).rgb;
            float reg=1.-smoothstep(.12,.16,min(abs(lane+.054),abs(lane-.088)));
            float trim=max(abs(sc.x-.5),abs(sc.y-.5));
            if(trim<.56){
                if(magenta.g>.52)c=petal;
                if(mint.g>.52)c=sea;
            }
            if(plate.g>.48&&trim<.5){
                float dots=length(fract(mat2(81.,-47.,47.,81.)*p)-.5);
                vec3 paper=slice<0.?snow:(slice>0.?mix(sea,snow,.61):petal);
                vec3 tone=slice==0.?deep:mix(ink,deep,.83);
                vec3 printx=mix(tone,paper,plate.r);
                if(slice==0.)printx=mix(petal,snow,1.-plate.r);
                if(slice==0.&&tear<.005)printx=mix(snow,deep,plate.r);
                float chroma=max(0.,max(magenta.r,mint.r)-plate.r);
                printx=mix(printx,magenta.r>mint.r?petal:sea,.94*chroma);
                if(tear<-.053&&slice<0.)printx=mix(deep,sea,.9*plate.r);
                printx=mix(printx,deep,.32*(1.-smoothstep(.13,.24,dots))*step(.056,tear));
                if(gap<.017)printx=lane>0.?deep:petal;
                if(gap<.008)printx=snow;
                if(abs(tear-.057)<.013&&lane<.09)printx=deep;
                if(abs(tear-.057)<.005&&lane<.09)printx=sea;
                if(abs(edge)<.0037||(-.042<edge&&edge<-.022))
                    printx=mix(deep,texture(pic,uv+1.8*d/wh).rgb,.73);
                c=printx;
            }
        }
    }else{
        // A small, incomplete floret opens into a sheaf. The breaking point
        // moves across the negative space; each seed takes a different path out.
        float age=f-9126.;
        float release=max(0.,age-9.0);
        float az=.29+.035*age+.012*release*release;
        vec2 core=vec2(.328-.005*age,.425-.004*age)-vec2(.0062,.0038)*release*release;
        vec2 p=(uv-core)*wh;
        float reach=1.+.034*age+.016*release*release;
        float beatTime[6]=float[6](9126.,9128.,9129.,9131.,9132.,9134.);
        float angle[6]=float[6](0.,-2.72,2.24,-1.33,.62,3.04);
        float length0[6]=float[6](0.,.54,.46,.408,.38,.67);
        for(int i=1;i<6;i++){
            float t=f-beatTime[i];
            if(t<0.)continue;
            float j=float(i);
            float exitT=max(0.,release-.41*j);
            float theta=angle[i]+.036*sin(j)*age+.046*release;
            vec2 forward=vec2(cos(theta),sin(theta));
            vec2 right=vec2(-forward.y,forward.x);
            float l=length0[i]*reach*(.76+.24*smoothstep(-.1,1.85,t));
            if(i==4)forward=normalize(forward+vec2(-.165,.09)*release);
            right=vec2(-forward.y,forward.x);
            float leap=.038+.0057*exitT*exitT*j;
            vec2 u=p-forward*leap;
            vec2 q=vec2(dot(u,forward),dot(u,right))/l;
            q.y+=q.x*(1.-q.x)*.7*sin(1.7*j);
            vec2 tex=vec2(.02,.96)+vec2(.96*q.x+.46*q.y,-.93*q.x+1.06*q.y);
            if(max(abs(tex.x-.5),abs(tex.y-.5))>.50)continue;
            vec3 form=textureLod(samara,tex,1.05).rgb;
            if(form.g<.49)continue;
            vec3 col=i==1?sea:i==2?petal:i==4?sea:snow;
            vec3 on=mix(deep,ink,i==5?.34:.04);
            vec3 impression=mix(on,col,form.r);
            if(i==2||i==4)impression=mix(snow,mix(col,snow,.24),form.r);
            if(i==3)impression=mix(sea,snow,form.r);
            if(i==5)impression=mix(snow,deep,form.r);
            float border=1.-smoothstep(.015,.071,form.b);
            c=mix(impression,i==5?petal:snow,.92*border);
            if((i==2||i==4)&&q.y>.012)c=mix(on,snow,1.-form.r);
        }
        float r=(.112+.02*step(3.,age)+.028*step(8.,age))*reach;
        vec2 q=mat2(cos(az),sin(az),-sin(az),cos(az))*p/r;
        vec2 txy=vec2(.492,.495)+.45*q;
        vec3 form=textureLod(floret,txy,1.35).rgb;
        float inc=step(8.,age);
        float star=sqrt(abs(q.x))+.96*sqrt(abs(q.y));
        float tear=abs(q.y+.25*q.x);
        if(form.g>.51&&max(abs(txy.x-.5),abs(txy.y-.5))<.5){
            vec3 d=q.x<0.?sea:petal;
            vec3 p0=mix(d,snow,.79+.21*step(q.y,.12));
            c=mix(deep,p0,form.r);
            if(length(q)<.45)c=mix(snow,mix(deep,ink,.5),form.r);
            if(form.b<.049)c=d;
            if(star<.52+.19*inc)c=inc>0.?snow:petal;
            if(star<.25+.175*inc)c=inc>0.?deep:snow;
        }
    }
}
