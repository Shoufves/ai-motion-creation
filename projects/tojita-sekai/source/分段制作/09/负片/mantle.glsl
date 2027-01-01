uniform sampler2D Butte,Port;
const vec3 stock=vec3(.996,.997,1.);
const vec3 underlay=vec3(.019,.048,.126);

float passband(float d,float l,float h){
    return inkAA(d-l)*inkAA(h-d);
}
vec4 fragment0(sampler2D atlas, vec2 t) {
    vec2 a=vec2(.5)-abs(t-.5);
    return textureGrad(atlas,clamp(t,.0003,.9997),dFdx(t),dFdy(t))*inkAA(min(a.x,a.y));
}

// The fast streaks visible through the holes are projections of parallel
// grooves in a plate. Each streak has its own source distance and exposure.
vec3 score(vec2 q,float id,float start,float side,float angle,float gauge){
    float dt=f-start;
    if(dt< -14.||dt>19.)return vec3(0.);
    float a=side*q.x;
    float d=q.y-angle*q.x;
    float slope=d/max(.035,a);
    float band=ss(gauge,.0,abs(slope-.026))*ss(.028,.16,a);
    float impulse=ss(-14.,-4.,dt)*ss(18.,8.,dt);
    float body=0.;
    for(int j=0;j<8;j++){
        float g=float(j);
        float u=hash(vec2(id*17.5,g));
        float v=hash(vec2(14.+g,id*3.3));
        float w=(.00037+.00254*sq(u))*max(.49,a+.246);
        float x=(.037*g+.11*v-.13)*gauge*2.2;
        float along=exp((dt+14.*v-6.)*(.211+.079*u));
        float head=wedge(a,.058*along,1.1*along,.016*min(along,2.));
        float cut=blade(d-a*x,w);
        float width=.52+.48*ss(.042,.57,a);
        body+=head*cut*width;
    }
    float blue=passband(slope,-.06,.046);
    return impulse*band*max(vec3(min(body,1.)),underlay*.83*blue);
}

// A stone face in three cuts. The forks in the ice ridge are actual openings
// through which the far fast grooves and the opposite bank can be seen.
vec3 spur(vec3 c,vec2 q,int layer){
    int j=layer;
    float at=float[3](10955.,10972.,10985.)[j];
    float dt=f-at;
    if(dt< -22.||dt>16.)return c;
    float signX=j==1?1.:-1.;
    float signY=j==0?1.:-1.;
    float age=ss(-21.,-7.,dt);
    float mag=exp(-dt*float[3](.124,.107,.16)[j]);
    vec2 w=q*mag*vec2(signX,signY);
    float cut=float[3](.41,-.323,-.28)[j];
    float edge=float[3](.103,.075,.147)[j];
    float pitch=w.x;
    float depth=w.y-cut*w.x-edge;
    vec2 uv0=vec2(1.071-.82*pitch,.488-depth*1.62);
    // The first press is blue-black; the next is its inverse impression.
    vec4 cut0;
    if(j==1){
        vec2 hanging=vec2(.019+.732*pitch,.853-.623*pitch-1.61*depth);
        cut0=fragment0(Port,hanging);
    }else{
        if(j==2)uv0.y=.963-uv0.y+.092*pitch;
        cut0=fragment0(Butte,uv0);
    }
    float vt=lum(cut0.rgb)/max(.003,cut0.a);
    float ridge=inkAA(vt-.533);
    float ink=mix(.935*ridge+.065,1.-ridge,j==1?1.:.0);
    float shadow=inkAA(vt-.816);
    float strokes=passband(vt,.669,.695);
    float channel=passband(depth-.09*pitch,.041,.059);
    float serrate=abs(fract((depth+.09*pitch)*113.)-.5);
    float tooth=ss(.3,.18,serrate)*ss(.44,.1,fwidth(serrate));
    ink=mix(ink,1.-ink,channel*.89);
    vec3 coat=mix(underlay*.71,stock,clamp(.87*ink+.7*strokes+.16*shadow*tooth,.0,1.));
    // Extend exposed paper beyond the outside face; the inboard end is pointed.
    float zone=ss(-.11,.16,pitch)*ss(.04,.164,abs(q.x)+.51*abs(q.y));
    float bright=passband(vt,.12,.46);
    float aperture=ss(.022,.122,vt)*ss(1.297,1.13,pitch);
    c=mix(c,coat,age*zone*cut0.a*aperture*(1.-.42*bright));
    float scratch=blade((depth-.021)/mag,.0011)+.6*blade((depth+.012)/mag,.00075);
    return max(c,vec3(scratch*.87*age*zone));
}

// Two living banks of a single sheet. The cutouts open into a white city,
// then the reverse contour of the mountain. The type itself stays unmasked.
vec3 atlasFrame(vec3 c,vec2 p){
    float time=f-10996.;
    float t=ss(10981.,11005.,f);
    float press=ss(11018.,11038.,f);
    float k=ss(11038.,11050.,f);
    float x=abs(p.x);
    float y=abs(p.y);
    float a=x/.88889;
    float wing=.131+.158*a*a;
    float target=.149+.057*a+.345*pow(a,2.16);
    float frameEdge=mix(wing,target,press);
    frameEdge+=k*(.03-.021*a);
    // The descending j sweeps through a larger arc than the capitals.
    float clearance=ss(11018.,11033.,f)*ss(11051.,11042.,f);
    frameEdge+=.064*clearance*ss(.055,.42,a)*ss(.94,.666,a);
    float flyin=ss(10981.,11004.,f);
    float drift=.63*(1.-flyin);
    float face=frameEdge+drift;
    float w=y-face;
    float z=clamp((f-11004.)/66.,0.,1.);
    float swell=1.+.18*z;
    // The distance between the two ridges increases from the same baseline
    // as the lettering. No ghost, line, reflection or tint in the centre.
    float reserve=ss(.002,.014,w);
    float glow=0.;
    float tint=0.;
    vec2 cap=vec2(.082+.64*a/swell,.793-1.131*w-.172*a-.059*z);
    vec3 rock=texture(Watershed,ping(cap)).rgb;
    vec2 crosscut=vec2(.44+.36*a-.033*z,.32+.93*w+.12*a);
    vec3 echo=texture(Watershed,ping(crosscut)).rgb;
    float l=lum(rock);
    float d=lum(echo);
    float screen0=passband(l,.28,.77);
    float lobe=.054+.145*(1.-a)+.03*z;
    float line0=w-lobe+.037*(d-.42);
    float crest=inkAA(line0+.094*(l-.4));
    float cliff=passband(line0,-.09,.182);
    // Open gaps are the silhouette of the two opposing peninsulas.
    float print1=screen0*cliff*crest;
    float white1=inkAA(l-.782)*inkAA(.183-line0)*crest;
    float hat=abs(fract((p.y-.141*x)*164.)-.5);
    float shade=ss(.32,.19,hat)*ss(.51,.22,fwidth(hat));
    float vein=passband(d,.224,.259)*crest;
    glow=max(glow,print1*(.74+.22*shade)+white1*(.035+.28*shade)+vein*.68);
    tint+=cliff*(.9-.82*white1);
    // A second, straight knife line cuts the lower contours in two.
    float line1=y-.451+.29*a+.038*z;
    float blade0=passband(line1,-.046,-.033)+passband(line1,-.028,-.026);
    glow=max(glow,blade0*(.3+.61*screen0)*crest);
    glow+=blade(line0+.051,.00085)*.58;
    glow*=1.-.89*passband(line1,.0,.017);
    // A strip cut out of the hanging city has roofs rather than a rectangle.
    vec2 mapUV=vec2(.038+.894*a/(1.+.105*z),.943-.866*a/(1.+.105*z)-(w-.083)*2.86+.05*z);
    vec4 port=fragment0(Port,mapUV);
    float pores=lum(port.rgb)/max(.002,port.a);
    float city=(.12+.84*inkAA(pores-.58))*(1.-.84*inkAA(pores-.936));
    city+=.54*passband(pores,.302,.336);
    float alpha=port.a*ss(.017,.112,pores)*ss(-.01,.04,a)*ss(.117,.06,w-.134);
    glow=mix(glow,city,alpha);
    tint=mix(tint,.88,alpha);
    // Different densities of printed slits run out towards the paper edges.
    float flash=0.;
    // Short exposures between the skylines. Even as the banks bow the
    // light in their slots travels straight, clear of the character edges.
    for(int i=0;i<9;i++){
        float g=float(i);
        float h=floor(g/3.);
        float phase=fract(time*(.046+.009*h)+.422*h+.065*mod(g,3.)+.095*step(.0,p.y));
        float depth=exp((phase-.57)*6.3);
        float head=wedge(x,depth*(.049+.028*h),depth*.87,.016);
        float angle=.142+.17*h+.145*press+.008*mod(g,3.);
        float offset=.153+.013*h+.034*press+.004*mod(g,3.)+drift;
        float slit=blade(y-offset-angle*x,.00074+.00113*head);
        flash=max(flash,slit*(.24+.76*head)*ss(.009,.08,x));
    }
    float rail=blade(w-.018,.0011)*passband(a,.025,.965);
    float mark=blade(w-.023,.00067)*passband(a,.092,.874);
    glow=max(glow,max(flash,.53*rail+.7*mark));
    float cutline=passband(w+.26*a,.157,.162);
    glow=max(glow,cutline*.56);
    vec3 result=max(underlay*clamp(tint,.0,1.),stock*clamp(glow,.0,1.));
    return max(c,result*t*reserve);
}

vec3 voidfield(vec2 p,vec3 ray){
    if(f<10930.)return vec3(.0003,.00054,.0011);
    vec2 q=p-vec2(.068,.032)*ss(10988.,10949.,f);
    vec3 c=vec3(0.);
    c=max(c,score(q,1.,10946.,1.,-.431,.14));
    c=max(c,score(q,2.,10953.,-1.,-.3,.22));
    c=max(c,score(q,3.,10959.,1.,.26,.19));
    c=max(c,score(q,4.,10962.,-1.,.68,.33));
    c=max(c,score(q,5.,10969.,1.,-.282,.17));
    c=max(c,score(q,6.,10977.,-1.,-.093,.17));
    c=max(c,score(q,7.,10983.,1.,.42,.32));
    c=max(c,score(q,8.,10991.,-1.,.125,.08));
    c=max(c,exposure(q,-.426,10948.,7.1,0.,.019,.43));
    c=max(c,exposure(q,2.681,10953.,6.2,.074,.078,.11));
    c=max(c,exposure(q,-.313,10956.,4.2,-.058,.117,.67));
    c=max(c,exposure(q,-2.72,10962.,4.,-.073,.055,.33));
    c=max(c,exposure(q,.284,10964.,5.1,.083,.145,.38));
    c=max(c,exposure(q,2.56,10970.,4.1,.03,.084,.48));
    c=max(c,exposure(q,-.14,10973.,3.9,-.078,.102,.34));
    c=max(c,exposure(q,-.81,10977.,5.8,-.032,.041,.21));
    c=max(c,exposure(q,.142,10985.,6.1,.01,.192,.12));
    c=max(c,exposure(q,-2.946,10989.,5.1,.019,.139,.24));
    c=max(c,exposure(q, .093,10992.,4.9,-.02,.066,.36));
    c=max(c,exposure(q,3.093,10996.,4.7,.014,.035,.22));
    c=max(c,exposure(q, .029,10999.,4.2,.011,.033,.42));
    c*=ss(10931.,10951.,f)*ss(11006.,11001.,f);
    c=proof(c,q,2.,10988.,1.,.0);
    c=spur(c,q,2);
    c=proof(c,q,1.,10977.,-1.,1.);
    c=spur(c,q,1);
    c=proof(c,q,0.,10965.,1.,.0);
    c=spur(c,q,0);
    c=forme(c,p);
    if(f>=11007.){
        float z=clamp((f-11008.)/10.,0.,1.);
        float w=.083+.436*(.66*z+.34*z*z)+.207*ss(11018.,11024.,f);
        c*=ss(w*.91,w*.91+.016,abs(p.x));
    }
    if(f>=10981.)c=atlasFrame(c,p);
    return c;
}
