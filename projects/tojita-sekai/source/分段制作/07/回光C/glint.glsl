vec2 point=vec2(.071,-.032);
    vec2 d=R(.202)*(p-point);
    float y=d.y-(.46*sq(d.x)+.14*d.x)*(1.-mark);
    float length0=.002+1.51*pow(max(mark,0.),2.3);
    float flash=s(8259.,8265.)*exp(-max(.0,frame-8265.)*.117);
    float reach=1.-smoothstep(.46*length0,length0,abs(d.x));
    float slit=(.56+.44*mark)*reach*s(8260.,8268.);
    float shade=1.-smoothstep(.001,.010,abs(y));
    vec3 ref=mix(vec3(.11,.829,1.),vec3(1.,.404,.516),smoothstep(-.002,.002,y));
    body+=slit*ref*(.41+.29*flash)*exp(-abs(y)*131.);
    body+=slit*vec3(.107,.44,.95)*exp(-abs(y)*26.)*(.13+.46*fine)*(.3+flash);
    body+=slit*ref*shade*(.3+.23*rough);
    body=mix(body,ice,stroke(y,.00065+.00025*fine)*slit);
    body+=corona(p,frame,rough);
    return body;
}
