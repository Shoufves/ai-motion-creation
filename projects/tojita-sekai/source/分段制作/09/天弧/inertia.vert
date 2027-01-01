if(mode>=13&&mode<=18){
        float a=(float(mode-12)*.46+float(n)*1.49);
        float drift=smoothstep(.08,2.65,s);
        float g=(f-10110.)*.053;
        float handed=n==0?1.:-1.;
        dx+=handed*drift*(.057+.045*cos(a+g));
        dy-=handed*drift*(.069+.038*sin(a-g));
        h+=smoothstep(.18,1.86,s)*(.058+.31*sin(a+dx*4.+dy*3.));
        if(mode==18){
            dx+=.071*sin(g*2.3+a)*drift;
            dy+=.074*cos(g*.93+a+4.*dx)*drift;
        }
    }
    if(mode>=19){
        float a=(f-10109.)*.046+float(mode);
        dy+=.078*sin(dx*7.+.4*a)+.08*cos(dx*4.+a*.49);
        h+=.21*cos(dx*6.+a*.63)+.57*dy;
    }
