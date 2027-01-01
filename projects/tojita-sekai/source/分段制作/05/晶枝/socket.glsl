// Bed-local contact penumbra. uv is the same growth chart as outcrop().
    float dx=uv.x-.465+.043*(uv.y-.964)/.92;
    float dy=(bed-.071);
    float shadow=abs(dx-.56*dy)+abs(dy+.04*dx)*1.88;
    float rimWidth=.094+.013*chip.g+.009*wood.r;
    c=mix(c,Prussian,.47*ss(rimWidth,.021,shadow));
    float split=abs(dx+.14*abs(dy)-.02)+1.73*abs(dy);
    c=mix(c,trim,.39*ss(.065,.036,split));
    c=mix(c,ice,.73*(1.-ss(.003,.008,abs(shadow-.074)))*ss(.10,.056,bed));
