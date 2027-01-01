    if(beat>23.32&&beat<97. && !(mode>=75.&&mode<=77.) && !(mode>=201.&&mode<=203.)){
       vec3 A=retreat-flare, B=wakeEnd-retreat;
       vec3 v0=flare+A*sat(dot(pos-flare,A)/max(.1,dot(A,A)))-pos;
       vec3 v1=retreat+B*sat(dot(pos-retreat,B)/max(.1,dot(B,B)))-pos;
       vec3 deltaL=dot(v0,v0)<dot(v1,v1)?v0:v1;
       float rangeL=length(deltaL);
       float lamp=smoothstep(23.34,25.,beat)*(1.-smoothstep(63.,64.,beat)+smoothstep(66.16,67.48,beat))*(1.-smoothstep(95.65,97.,beat));
       float cosine=abs(dot(n,deltaL/max(.001,rangeL)));
       float fringe=pow(1.-abs(dot(n,normalize(org-pos))),3.);
       float falloff=lamp*exp(-rangeL*.019)*(.18+.74*cosine+.27*fringe);
       vec3 lit=mix(vec3(.2,.82,1.),vec3(.99,.34,.46),smoothstep(-20.,20.,dot(deltaL,vec3(.61,-.5,.5))));
       c+=lit*falloff*(.46+.42*pat)+milk*exp(-rangeL*.073)*lamp*(.21+.4*fringe);
    }

