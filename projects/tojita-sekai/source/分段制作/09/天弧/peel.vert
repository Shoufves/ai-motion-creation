// Common surface, then the engraving lifts clear of its carrier. The curled tip goes first.
    float wing=0.;
    float shear=0.;
    float slip=0.;
    float phase=0.;
    if(mode==31 && n>=3){
        phase=f-10109.;
        float tip=1.-xy.x;
        float layer=float(n-3);
        float t=smoothstep(48.+4.*layer,86.+5.*layer,phase+8.*tip);
        float late=smoothstep(70.,112.,phase);
        wing=t;
        shear=layer;
        slip=late;
        h+=t*(.46*(xy.x-.46)-.21*layer)+.35*late;
        dy+=t*(.125*tip-.28*dx*dx-.154*layer);
    }
    if(mode==24 && n>=3){
        phase=f-10390.;
        float layer=float(n-3);
        float k0=layer-1.5;
        float t=smoothstep(47.+layer*.93,82.+layer*.93,phase+5.*xy.y);
        float late=smoothstep(71.,111.,phase);
        wing=t;
        shear=k0;
        slip=late;
        h+=t*(k0*.058+.24*(xy.x-.4));
    }
