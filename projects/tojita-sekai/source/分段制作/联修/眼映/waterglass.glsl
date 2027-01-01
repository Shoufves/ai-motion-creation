uniform sampler2D china;
vec3 irisprint(vec3 pigment,vec2 z){
    vec2 d=(z-pupil)*7.;
    vec2 globe=vec2(.948*d.x-.318*d.y,.318*d.x+.948*d.y);
    vec2 st=globe/vec2(130.,246.);
    float radius=length(st);
    float body=1.-sm(.52,.922,radius);
    float lid=sm(-180.,-101.,d.y+.3*d.x);
    if(body*lid<.0001)return pigment;
    float t=arcTime();
    float l=S(9807.,9829.);
    float surge=.5*ease(9759.,9777.)+.64*S(9773.,9799.);
    // The buildings follow a curving corneal surface and continue into
    // the iris fibres. The ink glint is left in front of the glass.
    vec2 bend=st*(1.+.45*dot(st,st));
    vec2 cityuv=turn(.012*t+.45*surge+.28*l)*(bend+vec2(.037,-.006));
    cityuv*=vec2(.343,.337)/(1.+.033*sin(.134*t)+.32*l);
    vec3 roofs=texture(city,.5+cityuv,.23).rgb;
    float rr=length(cityuv)+.011*(roofs.g-.53);
    vec3 glow=texture(cloud,.45+cityuv+vec2(.118*sin(t*.08),.036)).rgb;
    float shore=sm(.110,.153,rr);
    float rim=exp(-abs(rr-.132)*158.);
    float grazing=sm(.016,.43,st.y-.79*st.x-.24*sin(.09*t));
    float east=sm(.21,.47,st.x+.17*sin(.13*t))*sm(-.24,.13,st.y);
    vec3 reflection=mix(mix(ink,glow,.23),roofs,shore);
    reflection*=vec3(.82,.91,1.);
    float fresnel=.38+.40*sm(-.35,.54,st.y)+.27*grazing+.15*east;
    vec3 c=pigment*(1.-.28*shore)+reflection*(.096+.73*shore)*fresnel;
    c+=mix(lapis,cyan,.6+.21*st.y)*rim*(.28*grazing+.14*east);
    c+=vec3(.063,.082,.1)*(grazing+.38*east)*exp(-abs(rr-.158)*25.);
    c+=vec3(.059,.096,.128)*glow.b*exp(-abs(st.y-.39+.18*st.x));
    float beam=globe.y+.12*globe.x+136.-275.*ease(9758.,9779.)+242.*S(9793.,9819.);
    c+=vec3(.38,.42,.49)*(exp(-abs(beam)*.093)+.3*exp(-abs(beam+9.)*.41));
    float glint=soft(d-vec2(-40.+9.*sin(t*.061),-32.+22.*cos(t*.073)),vec2(9.,15.));
    c+=vec3(.36,.58,.62)*glint;
    return mix(pigment,c,body*lid*(1.-.75*sm(.63,.88,pigment.r)));
}

