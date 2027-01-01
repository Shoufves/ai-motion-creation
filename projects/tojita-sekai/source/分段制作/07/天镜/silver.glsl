if(mode==31.||mode==32.){
        float delta=u-lead;
        if(u<178.+abs(v)*44.||delta>97.||u<2660.&&u>2310.)discard;
        float side=mode==31.?-1.:1.;
        float sway=sin(.0041*u+side);
        vec2 p=vec2(.0027*u+v*.27, v*.81+sin(.013*u+v*2.)*.092);
        vec3 lin=texture(etch,tile(p)).rgb;
        vec3 pl=texture(feather,tile(vec2(p.x*1.19,p.y+.066))).rgb;
        float rip=texture(fiber,vec2(.0073*u+v*.13,v*3.)).g;
        float chip=v+.038*lin.g-.098*pl.b+.025*rip;
        float sh=sin(.025*u+side*1.7)*.17;
        if(chip>.728+sh+.12*sin(v*5.+u*.073)-.63*smoothstep(27.,97.,delta))discard;
        float yy=v+.006*sin(.23*u)+.006*(rip-.5);
        float gr=inkdots(vec2(.62*u,87.*v)+.33*rip,.3-.21*lin.r);
        float bright=step(.0,side*cos(.00298*u+.3));
        float d=smoothstep(.0,.42,chip+.29*lin.g);
        vec3 glaze=mix(vec3(.21,.52,.907),milk,.28+.82*pl.r);
        vec3 dark=mix(indigo,blue,.14+.65*lin.r);
        float glint=exp(-abs(delta+46.)*.023);
        c=mix(mix(dark,lin,.26),mix(glaze,pl,.82*d),bright);
        c=mix(c,indigo,gr*.32);
        c=mix(c,side<0.?jade:cherry,.91*(1.-smoothstep(.014,.025,max(yy*.9,yy+sh*.15))));
        c=mix(c,milk,rim(yy-.005,.004));
        c+=glint*vec3(.44,.71,.822)*exp(-v*6.7);
        c=mix(c,mix(indigo,milk,bright),.48*smoothstep(27.,102.,delta));
    }else if(mode>=33.&&mode<=36.){
        float dt=lead-u;
        float w=mode==33.?-1.:1.;
        float r=clamp((lead-metres)*.48,14.,83.)*(1.+w*.31);
        if(dt<0.||dt>r||u<21.||u>881.&&u<2640.)discard;
        c=mix(milk,w<0.?cherry:jade,smoothstep(.46,.83,abs(v))*.97);
        if(w>0.)c=mix(c,indigo,.56*smoothstep(.42,.39+.07,v));
    }else if(mode>=41.&&mode<=45.){
        float offset=seed-metres;
        float ahead=seed-lead;
        float heat=1.-smoothstep(5.,64.,abs(ahead+19.));
        float side=dye.y;
        vec2 p=vec2(.12,.06)+tc*.81+vec2(.27*sin(seed),.3*sin(seed*.037));
        vec3 cloud=texture(etch,tile(p)).rgb;
        vec3 curl=texture(feather,tile(vec2(.72*u,.96*v)+p*.32)).rgb;
        float mark=texture(fiber,vec2(u+.12*sin(5.9*v),3.2*v+.24*u)+seed*.011).r;
        float pressure=(1.-smoothstep(.0,.28,abs(fract(beat+.429)-.5)));
        float h=lines(59.*v+.13*mark-6.2*sin(4.15*u+v),.17);
        vec3 pig=ink(ix);
        if(mode==41.||mode==42.){
            float range=mode==41.?56.:95.;
            if(offset>range||offset<-48.)discard;
            float at=smoothstep(.0,range,offset);
            float carve=.053*sin(.1*seed+u*45.)+.051*(mark-.3);
            if(v+carve>1.-at*at-.31*cloud.r||u<.013+at*.27||u>.98-at*.18)discard;
            c=mix(milk,pig,.07+.69*cloud.r+.079*h);
            c=mix(c,indigo,.89*(1.-smoothstep(.0,.14,v+carve)));
            c=mix(c,cloud,.88*smoothstep(.22,.74,v+.31*mark));
            c=mix(c,milk,rim(v-.132-carve*.07,.009));
            c=mix(c,side<0.?cherry:jade,rim(v-.095,.005));
            c=mix(c,ink(0.),pressure*.27);
        }else if(mode==43.||mode==44.){
            if(ahead>520.)discard;
            float at=smoothstep(213.,520.,ahead);
            float gouge=.21*(1.-cloud.r)+.12*(.65-mark);
            float line=v+.141*sin(seed+.31*u)+.14*mark;
            if(v+gouge>1.-at)discard;
            float dotting=inkdots(tc*vec2(220,132)+mark*.19,.267-.13*cloud.g);
            c=mix(ink(ix),milk,.097+.096*mark);
            if(ix>3.5||ix<1.5)c=mix(c,cloud,.07+.56*smoothstep(.14,.6,v));
            else c=mix(c,curl,.14+.76*smoothstep(.11,.73,line));
            c*=.97+.05*mark-.32*dotting-.08*h;
            c=mix(c,indigo,.72*(1.-smoothstep(.034,.106,line)));
            c=mix(c,milk,rim(v-.018,.007)*.9);
            c+=heat*.26*cloud.g;
            if(mode==44.)c=side>0.?mix(cherry,indigo,.46):jade;
            c=mix(c,vec3(.746,.833,.989),.54*at);
        }else{
            if(ahead>357.||offset<-242.)discard;
            vec3 a=texture(feather,tc).rgb;
            float mask=1.-min(a.r,a.g);
            if(mask<.12+.75*smoothstep(209.,357.,ahead))discard;
            c=a;
            if(ix>1.5)c=mix(indigo,mix(milk,pig,.55),.98*a.g);
            c=mix(c,blue,.25*inkdots(tc*vec2(304,201),.233)*a.g);
        }
    }
