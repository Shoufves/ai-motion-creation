if(mode>=975.){
        float lived=beat-(mode-1000.);
        if(lived<-.88||lived>1.09)discard;
        float key=floor(v*.5);
        float x=v-key*2.;
        float dr=mode-1000.;
        vec2 src=tile(vec2(u+.21*sin(dr*6.4),x*.83+.37*sin(4.64*dr)+.17*u));
        vec3 high=texture(etch,src).rgb, low=texture(feather,src).rgb;
        float g=texture(fiber,vec2(1.77*u,.73*x+dr)).r;
        float gap=(1.-smoothstep(-.86,-.19,lived));
        float e=gap*gap;
        float trail=x+.067*(g-.5)+.123*(high.r-.43)+.089*sin(dr+15.*u);
        float wings=smoothstep(.0,.29,u)*(1.-smoothstep(.704,1.,u));
        if(key<6.){
            if(trail<.104+.094*e||trail>(.43+.46*low.g+.19*g)*(1.-e)*(.23+.77*wings)||wings<.013)discard;
            float ridge=smoothstep(.13,.68,trail);
            float print=lines(.42*g+x*43.+sin(u*14.+dr)*1.92,.21);
            float stop=inkdots(vec2(212.*u,101.*x),.32-.22*high.g);
            vec3 cyan=vec3(.19,.824,.934);
            float front=smoothstep(.31,.98,high.g+.09*g);
            c=mix(milk,low,.17+.67*ridge);
            if(key==1.)c=mix(blue,high,.47+ridge*.22);
            if(key==2.)c=mix(indigo,mix(cyan,milk,front),.41+ridge*.55);
            if(key==3.)c=mix(ink(4.),high,.09+.91*front);
            if(key==4.)c=mix(vec3(.104,.292,.89),milk,front*.8+.14);
            c=mix(c,key<.5?blue:milk,.24*print*ridge);
            c=mix(c,indigo,.26*stop);
            c=mix(c,key>2.5?milk:indigo,rim(trail-.111,.025)*.81);
            c=mix(c,mod(floor(dr),2.)==0.?cherry:jade,rim(trail-.157,.008)*.94);
        }else{
            if(lived<-.31||u<.08||u>.92)discard;
            c=mix(milk,blue,.83*high.g);
        }
    }
