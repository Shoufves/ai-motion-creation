if(mode>=50.&&mode<=53.){
        float s=(u-dye.x)/(dye.y-dye.x);
        float side=dye.z;
        float gap=u-lead;
        float q=mode==51.?0.:v;
        float k=q*side;
        float hot=1.-smoothstep(.0,93.,abs(gap));
        vec2 st=vec2(q*.88+.54*s+.05*sin(v*7.),s*1.29+.17*k);
        vec3 mat=texture(etch,tile(st)).rgb;
        vec3 storm=texture(feather,tile(vec2(1.57*s-.18*k,.937*q))).rgb;
        float grit=texture(fiber,vec2(k*8.,s*4.)).r;
        float spr=texture(marble,vec2(2.62*s,2.4*k)).g;
        float flank=smoothstep(0.,.1,s)*(1.-smoothstep(.92,1.,s));
        if(mode==50.&&(v>.76+.25*storm.r-.054*grit||flank<q*.92))discard;
        float scythe=.063*sin(8.21*s+side)+.036*sin(28.6*s)+.035*grit;
        float rib=lines(k*137.+.3*grit+sin(s*6.4)*5.06,.143);
        float hull=inkdots(vec2(242.*s,110.*k),.32-.18*mat.g);
        float lip=q+scythe;
        float w=1.-smoothstep(-211.,0.,gap);
        vec3 cold=vec3(.014,.067,.31);
        vec3 top=mix(vec3(.49,.694,.982),milk,.4+.55*mat.r+.11*spr);
        if(side>0.)top=mix(top,storm,.61*smoothstep(.1,.32,q));
        else top=mix(top,mat,.41*smoothstep(-.12,.9,lip));
        top=mix(top,cold,.25*rim(lip-.27,.005));
        top=mix(top,indigo,.19*hull+.24*rib*smoothstep(.3,.6,q));
        top=mix(top,mix(indigo,blue,mat.g*.73),1.-smoothstep(.071,.117,lip));
        if(side<0.){
            float wb=mat.r*.7+.3*spr;
            top=mix(mix(indigo,blue,wb),milk,smoothstep(.57,.81,mat.r+.15*grit)*.91);
            top=mix(top,indigo,.27*hull+.32*rib);
            top=mix(top,storm,.69*smoothstep(.11,.4,q+mat.g*.19));
        }
        vec3 colour=side>0.?cherry:jade;
        c=mix(top,colour,.94*rim(q-.007-.018*grit-.006*spr,.006)*w*mix(.12,1.,smoothstep(.12,.75,mat.r)));
        c=mix(c,milk,1.-smoothstep(.003,.012,q));
        c+=vec3(.3,.82,.87)*hot*exp(-q*14.);
        if(mode==51.)c=mix(indigo,mix(blue,colour,.6),v*.81)+.25*vec3(.0,.30,.78)*grit;
        if(mode==52.){
            float amp=1.-smoothstep(0.,120.,abs(gap));
            if(v>amp*(.58+.35*grit)||s<.089||s>.938)discard;
            c=mix(milk,vec3(.26,.874,1.),v*.48);
        }
    }else if(mode>=54.&&mode<=56.){
        vec3 art=texture(etch,.05+tc*.91).rgb;
        vec3 inked=texture(feather,.08+tc*.86).rgb;
        float dot0=inkdots(vec2(132.*u,82.*v)+.19*pat,.34-.22*art.g);
        float rib=lines(.3*pat+v*103.+sin(8.*u)*1.4,.176);
        if(mode==56.){
            vec2 addr=vec2(u,dye.y*v);
            float r=length(addr);
            if(r>1.)discard;
            float h=sin(u*6.28+.8*v);
            vec3 plate=texture(etch,.5+vec2(.41,.44)*addr).rgb;
            vec3 storm=texture(feather,.5+vec2(-.47,.47)*addr).rgb;
            vec3 inside=mix(indigo,blue,.1+.54*plate.g);
            c=mix(inside,milk,.97*plate.r*plate.r);
            c=mix(c,indigo,.32*dot0);
            c=mix(c,mix(milk,jade,storm.r*.68+.1),smoothstep(.817,.962,r+.127*(storm.g-.5)));
            c=mix(c,dye.y>0.?cherry:jade,rim(r-.892,.013)*smoothstep(-.46,.22,h));
            c=mix(c,milk,rim(r-.977,.014)+rim(r-.842,.007));
            c+=vec3(.47,.89,.92)*exp(-v*22.)*(1.-smoothstep(0.,251.,abs(seed-lead)));
        }else{
            c=mix(ink(ix),milk,.18*art.g+.073);
            c=mix(c,inked,smoothstep(.15,.93,v+art.g*.21));
            c*=1.-.28*dot0-.22*rib;
            c=mix(c,indigo,1.-smoothstep(.03,.104,v));
            c=mix(c,milk,rim(v-.071,.007));
            if(mode==55.)c=mix(indigo,blue,.37*art.r);
        }
    }else if(mode==59.){
        vec3 inkstain=texture(feather,tc).rgb;
        float offset=seed-metres;
        if(abs(offset)>398.)discard;
        float distant=smoothstep(57.,395.,abs(offset));
        if(1.-min(inkstain.g,inkstain.r)<.11+.85*distant)discard;
        vec3 paper=texture(etch,tc).rgb;
        c=mix(inkstain,ink(ix),.31+.24*paper.g);
        c=mix(c,milk,inkdots(vec2(u*187.,v*74.),.24)*.41);
    }else if(mode==57.||mode==58.){
        float far=seed-metres;
        float range=mode==57.?59.:144.;
        if(far>range||far< -61.)discard;
        float gate=smoothstep(.13*range,range,far);
        vec3 art=texture(etch,tile(vec2(u,.83*v)+.1*sin(seed))).rgb;
        float grain=texture(fiber,vec2(.04*seed+u,3.*v)).g;
        float w=.42+.35*art.r+.35*grain+.15*sin(19.*u+.14*seed);
        if(v>w*(1.-gate)||v<.26*(1.-grain)+gate*.24)discard;
        c=mix(mix(ink(ix),blue,.33),milk,.19+.78*art.r);
        c=mix(c,indigo,.48*(1.-smoothstep(.08,.32,v)));
        c=mix(c,ix<1.?jade:cherry,rim(v-.279-.16*u,.023)*.69);
        c=mix(c,milk,rim(v-.216,.013));
    }
