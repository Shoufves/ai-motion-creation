if(beat>=29.){
        float hold=step(63.7,beat)*(1.-step(66.82,beat));
        float xx=mod(k,8.);
        float amp=xx==0.?1.:xx==4.?.8:xx==7.?.72:xx==2.?.51:.0;
        if(beat>=56.&&beat<64.)amp=.84;
        s=amp*(1.-smoothstep(.085,.304,q))*(1.-hold);
    }
