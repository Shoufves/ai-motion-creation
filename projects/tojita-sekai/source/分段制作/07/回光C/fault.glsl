// Two events on the printed side of the sky. pic is the actual unlit
// registration source for the coloured separations. Keep the optic open.
if((f>=8968.&&f<=8990.)||(f>=9126.&&f<9149.)){
    vec3 deep=vec3(.009,.038,.206), ink=vec3(.07,.19,.62);
    vec3 snow=vec3(1.,.995,.959), sea=vec3(.11,.969,.863), petal=vec3(1.,.112,.37);
    vec2 wh=vec2(1.777778,1.);
    if(f<9000.){
        float age=f-8968.;
        float start=smoothstep(-.8,5.9,age);
        float swing=smoothstep(5.,11.,age);
        float close=smoothstep(15.,22.25,age);
        float a=start*(1.-close);
        float first=exp(-.69*abs(age-3.));
        float second=exp(-.55*abs(age-10.));
        float last=exp(-.75*abs(age-15.));
        float hit=first+second+.81*last;
        vec2 origin=vec2(.711+.051*start-.051*swing+.115*close,.36+.067*start-.09*swing-.106*close);
        float angle=.265+.29*start-.23*swing-.17*close;
        mat2 weave=mat2(cos(angle),sin(angle),-sin(angle),cos(angle));
        vec2 p=weave*((uv-origin)*wh);
        // The negative is cut from the same furrow, not a growing stamp.
        // Peel in both directions along its ridge. The cut crosses the
        // trough, exposing the lower copy for a few frames on the second hit.
        float width=.266+.213*start+.17*swing;
        float local=p.x/width;
        float lane=p.y+.115*local*local-.056*local+.006*step(.12,local)
                   -.02*step(.274,local)+.014*step(.36,local)
                   +.017*step(-.43,local)-.010*step(-.22,local);

        float row=lane<-.046?-1.:(lane>.059?1.:0.);
        float side=(row==0.)?-1.:row<0.?.79:.38;
        float slip=(.016+.059*hit+.019*swing+.053*close)*a;
        float shear=side*slip+.058*lane*start;
        vec2 shift=vec2(shear,.36*slip*row+.084*shear);

        vec2 pos=p+shift;
        float dy=pos.y+.14*pos.x*pos.x;
        float stem=dy-.08*pos.x;
        float ridge=abs(stem)-(.018+.065*start);
        // A broken transverse impression catches in the pre-existing weave.
        float gap=min(abs(lane+.046),abs(lane-.059));
        float strip=smoothstep(.002,.022,gap);
        float reach=.011+.17*start+.089*swing-.20*close;
        vec2 d=transpose(weave)*shift/wh;
        vec2 at=uv+d;
        vec3 back=textureLod(pic,1.-abs(1.-abs(at)),0.).rgb;
        float raw=dot(back,vec3(.22,.64,.14));
        float band=abs(lane+.059*pos.x)*(1.+.74*abs(local));
        float edge=band-reach*max(.0,1.-local*local);
        float m=(1.-smoothstep(-.012,.009,edge+.021*(raw-.5)))
                *(1.-smoothstep(.68,.84,abs(local)))*smoothstep(.544,.613,uv.x)
                *(1.-smoothstep(.168,.243,abs(p.y+.071*local*local)));
        // A wedge of the high-contrast sky shifts first. Two colour passes
        // separate from its edge on the heavier stresses.
        vec2 diff=transpose(weave)*vec2(.008+.38*slip,.012*side*a)/wh;
        vec3 red=textureLod(pic,1.-abs(1.-abs(at+diff)),0.).rgb;
        vec3 blue=textureLod(pic,1.-abs(1.-abs(at-diff*.78)),0.).rgb;
        float rim=abs(red.g-blue.g);
        vec3 split=vec3(red.r,blue.g,blue.b);
        vec3 dye=red.r>blue.g?petal:sea;
        vec3 layer=mix(back,split,.71*a);
        layer=mix(layer,dye,smoothstep(.06,.51,rim)*.79*a);
        // The surface itself becomes the print screen at the fracture.
        float contact=step(-.24-start*.23,pos.x)*step(pos.x,.18+.24*swing);
        float dither=length(fract(mat2(75.,-41.,41.,75.)*pos)-.5);
        float print0=smoothstep(.18,.74,raw);
        float flip=step(.007,stem);
        float broken=step(.0,pos.x+.181*row-.056*floor(p.y*14.));
        float exposed=(1.-smoothstep(.0,.076,ridge))*contact;
        vec3 negative=mix(broken!=flip?sea:snow,broken!=flip?deep:petal,print0);
        negative=mix(negative,deep,.41*(1.-smoothstep(.123,.204,dither))*step(.48,raw));
        float rev=exposed*(.42+.39*swing+.18*hit);
        layer=mix(layer,negative,rev);
        layer=mix(layer,deep,(1.-strip)*.95);
        if(gap<.0065)layer=(lane>.0)?sea:petal;
        if(gap<.0027)layer=snow;
        c=mix(c,layer,m*min(1.,a+.41*hit));
    }else{
        float age=f-9126.;
        float release=max(0.,age-9.);
        float az=.29+.035*age+.012*release*release;
        vec2 core=vec2(.318-.006*age,.424-.004*age)-vec2(.0062,.0038)*release*release;
        vec2 p=(uv-core)*wh;
        float reach=1.+.034*age+.016*release*release;
        float beats[6]=float[6](9126.,9128.,9129.,9131.,9132.,9134.);
        float angle[6]=float[6](0.,-2.72,2.24,-1.33,.62,3.04);
        float wing[6]=float[6](0.,.61,.55,.517,.419,.71);
        float coreSize=(.135+.017*step(3.,age)+.019*step(8.,age))*reach;
        // Three sheets travel at different depths. A remote negative,
        // then the knife edge, then a foreground witness of the same rib.
        for(int layer=0;layer<3;layer++){
            for(int i=1;i<6;i++){
                float j=float(i);
                float t=f-beats[i];
                if(t<0.)continue;
                float fast=max(0.,t-.3);
                float exitT=max(0.,release-.41*j);
                float theta=angle[i]+.036*sin(j)*age+.046*release;
                float phase=(i==2||i==3)?1.:-1.;
                float travel=.038+.0057*exitT*exitT*j;
                float l=wing[i]*reach*(.755+.245*smoothstep(-.1,1.85,t));
                if(layer==0){
                    theta+=phase*(.27+.018*t);
                    l*=1.32+.011*t;
                    travel+=.035+.015*fast;
                }
                if(layer==2){
                    theta-=phase*(.118+.023*fast);
                    l*=1.31+.025*t;
                    travel+=.17+.018*fast*fast;
                }
                vec2 forward=vec2(cos(theta),sin(theta));
                if(i==4)forward=normalize(forward+vec2(-.165,.09)*release);
                vec2 right=vec2(-forward.y,forward.x);
                vec2 u=p-forward*travel;
                vec2 q=vec2(dot(u,forward),dot(u,right))/l;
                q.y+=q.x*(1.-q.x)*.66*sin(1.7*j);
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
                vec3 struck=mix(impression,i==5?petal:snow,.92*border);
                if((i==2||i==4)&&q.y>.012)struck=mix(on,snow,1.-form.r);
                if(layer==0){
                    struck=mix(ink,deep,form.r);
                    struck=mix(struck,i==2?sea:i==3?petal:snow,border);
                }else if(layer==2){
                    if(q.y<.02&&form.b>.058)continue;
                    if(form.r<.52&&form.b>.075)continue;
                    struck=mix(i==3?petal:i==2?sea:snow,on,form.r);
                    if(i==4)struck=mix(sea,deep,form.r);
                }
                float safe=.48+.021*age+.025*min(3.,release);
                float clear=smoothstep(.0,.095,safe+.38*abs(uv.y-.48)-uv.x);
                c=mix(c,struck,clear*(1.-smoothstep(.75,1.7,uv.x)));
            }
        }
        vec2 q=mat2(cos(az),sin(az),-sin(az),cos(az))*p/coreSize;
        vec2 txy=vec2(.492,.495)+.45*q;
        vec3 form=textureLod(floret,txy,1.35).rgb;
        float inc=step(8.,age);
        float star=sqrt(abs(q.x))+.96*sqrt(abs(q.y));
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
