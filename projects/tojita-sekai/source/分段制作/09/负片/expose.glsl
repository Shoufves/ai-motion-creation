// The printed landscape is cut into three real depth planes. Areas with no
// emulsion are open and reveal the faster straight streaks printed behind.
float inkAA(float d){
    float w=clamp(.62*fwidth(d),.0014,.059);
    return ss(-w,w,d);
}
vec3 proof(vec3 c,vec2 q,float id,float shot,float side,float dark){
    float dt=f-shot;
    if(dt< -19.||dt>18.)return c;
    float age=ss(-19.,-6.,dt);
    float distance=exp(-dt*(.117+.018*id));
    vec2 r=q*distance;
    float y=r.y*side;
    float x=r.x;
    // Three oblique folds, whose holes are part of the horizon, not overlays.
    float pitch=float[3](-.426,-.275,.518)[int(id)];
    float edge=float[3](.060,.117,.127)[int(id)];
    edge+=.061*ss(6.,14.,dt);
    float crease=y-pitch*x-edge;
    if(crease<-.26||crease>.925)return c;
    float height=crease;
    vec2 t=vec2(.53+x*.372,.71-height*.97-.09*x);
    if(id==1.)t=vec2(.39-x*.44,.58-height*.82);
    if(id==2.)t=vec2(.64+x*.52,.46-height*.86+.231*x);
    vec3 print0=textureGrad(Watershed,ping(t),dFdx(t),dFdy(t)).rgb;
    vec3 print1=texture(Watershed,ping(vec2(1.-t.x,.21+t.y*.77+id*.123))).rgb;
    float v=lum(print0);
    float shadow=lum(print1);
    float m=v-.405;
    float mark=clamp(.131*(v-.37)+.049*(shadow-.36),-.093,.119);
    float d=crease+mark+.186*max(0.,abs(x+.16)-1.18);
    float cap=.376+.042*id+.079*clamp(x,-1.5,1.5)+.24*mark;
    float top=cap+.083*(shadow-.6)-height;
    float near=inkAA(d)*inkAA(top);
    float opacity=near*age;
    float rim=(blade(d/distance,.00136)+blade((d-.009)/distance,.00077))*ss(.0,.14,top);
    // Preserve black faces, hatch only one of the two facets of each ridge.
    float land=inkAA(m);
    float stone=inkAA(v-.76);
    float trace=inkAA(shadow-.55);
    float granite=inkAA(.028-abs(v-.27));
    float deck=inkAA(.064-abs(shadow-.72));
    float mask=land*(.98-.91*stone)+stone*deck+granite*.77;
    float engraving=mix(mask,1.-mask,dark);
    float seam=inkAA(height-.14+.37*abs(x+.33));
    float alias=height+.113*x+.16*id;
    float density=abs(fract(alias*82.)-.5);
    float lines=ss(.31,.22,density)*ss(.39,.12,fwidth(alias*82.));
    float cut=inkAA(.007-abs(height+.07*x-.176));
    float sliver=inkAA(.027-abs(height+.105*x-.13));
    float court=inkAA(.097-abs(height+.018-.36*max(.0,abs(x+.17)-.24)));
    float ledge=inkAA(.131-abs(height-.304+.084*x));
    float printShade=mix(engraving,.88*engraving+.38*lines,seam);
    if(id==0.)printShade=mix(printShade,max(land*.96,trace*.66),ledge*.92);
    if(id==1.)printShade=mix(printShade,inkAA(.54-v),1.-court*.72);
    if(id==2.)printShade=mix(printShade,stone+.11*granite,ledge*.92);
    printShade=mix(printShade,1.-printShade,sliver);
    printShade=max(printShade,.85*cut);
    vec3 ink=mix(vec3(.001),vec3(.017,.039,.111),trace*seam);
    vec3 face=mix(ink,vec3(.976),clamp(printShade,.0,1.));
    // Perforations follow a real change in density of the original paper.
    opacity*=1.-inkAA(.133-v)*inkAA(.481-shadow)*.85;
    c=mix(c,face,opacity);
    c=max(c,vec3(.92,.94,1.)*min(1.,rim)*age);
    float wire=blade((crease+.023)/distance,.0012)+blade((crease+.028)/distance,.0007);
    float spar=blade((crease-.004)/distance,.003)*ss(.031,.009,abs(x+.33));
    return max(c,vec3(wire+spar)*age*ss(.36,.18,abs(d))*ss(.0,.08,top));
}

// Pairs of straight, folded strokes move outwards from the throat. As the
// last sheet closes they align into two flat rules, leaving the type clear.
vec3 forme(vec3 c,vec2 q){
    float dt=f-10996.;
    if(dt< -12.||dt>30.)return c;
    float close=ss(10994.,11008.,f);
    float release=ss(11007.,11018.,f);
    float living=ss(10984.,10994.,f)*ss(11023.,11013.,f);
    
    float edge=.136*(1.-close)+.0038+.041*release;
    float u=abs(q.x);
    float fold=(1.-close)*.286;
    for(int i=0;i<2;i++){
        float h=i==0?1.:-1.;
        float travel=(f-10991.)*.36+float(i)*1.35;
        float slant=h*q.y;
        float axial=mix(q.x*h,abs(q.x),.75);
        float y=slant-edge-fold*(.21+axial);
        float step1=exp(-travel*.28);
        vec2 map0=vec2(.48+q.x*step1,.39+step1*(y*2.1+.32*q.x));
        vec3 a=texture(Watershed,ping(map0)).rgb;
        float z=lum(a);
        float ink=inkAA(z-.31)*(1.-inkAA(z-.775));
        float whiteGap=inkAA(y)*inkAA(.17+.42*u-y);
        float v=clamp(y/(.031+u*.11),.0,5.);
        float positive=inkAA(.39-v);
        float breadth=ss(.96,.14,close);
        float negative=(1.-positive)*ink*ss(.0,.62,u)*breadth;
        float block=whiteGap*max(negative,positive*ss(.06,.31,u)*(.63+.3*ink)*breadth);
        float comb=0.;
        for(int j=0;j<7;j++){
            float g=float(j);
            float wire=(.0015+.0037*g+.0032*g*g)*(1.-close+.044);
            float z0=fract(.136*travel+.317*g);
            float t=exp(6.2*z0-4.2);
            float depth=ss(.001,.09,t)*wedge(u,t*.13,t*1.845,.04);
            comb+=blade(y-wire*(1.+.69*u),.00065+.0014*(1.-close))*depth;
        }
        float line=blade(y,.0008+.0015*(1.-close));
        float offset=.72*release;
        float run=ss(offset-.027,offset+.015,abs(q.x));
        float lock=ss(11012.,11007.,f);
        float k=max(block,clamp(comb*.73+line,0.,1.)*max(.46,lock));
        c=max(c,vec3(k*living*run));
    }
    return c;
}

vec3 voidfield(vec2 p,vec3 ray){
    if(f<10930.||f>11024.)return vec3(.0003,.00054,.0011);
    vec2 q=p-vec2(.068,.032)*ss(10988.,10949.,f);
    vec3 c=vec3(0.);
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
    c=proof(c,q,1.,10977.,-1.,1.);
    c=proof(c,q,0.,10965.,1.,.0);
    c=forme(c,p);
    if(f>=11007.){
        float z=clamp((f-11008.)/10.,0.,1.);
        float w=.083+.436*(.66*z+.34*z*z)+.207*ss(11018.,11024.,f);
        c*=ss(w*.91,w*.91+.016,abs(p.x));
    }
    return c;
}
