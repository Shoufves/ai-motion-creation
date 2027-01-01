// A reflected shore first fills the pupil, then is seen from inside.
// rho is the great-circle coordinate of its edge, not a screen-space outline.
vec3 horizon(vec2 p){
    vec2 v=(p-vec2(925.,522.))/1080.;
    float opening=ease(9828.,9844.);
    float swell=ease(9841.,9857.);
    float lean=S(9844.,9883.);
    float slip=S(9853.,9899.);
    float surge=ease(9876.,9905.);
    vec2 aim=vec2(.23-.43*opening+.31*swell,.02+.17*lean-.57*slip);
    float roll=.11+.39*opening-.78*lean-.16*slip;
    vec2 u=turn(roll)*(v-aim);
    float dist=1.20+dot(u,u)*.57;
    float drift=.19*S(9829.,9892.);
    vec2 air=turn(-.13+roll*.68)*vec2(.51,.77)*(v-aim)+.5;
    vec3 cl=texture(cloud,.5+.5*tanh(2.53*(air-.5))).rgb;
    vec3 c=mix(lapis,paper,cl.r);
    c=mix(c,vec3(.044,.11,.41),.34+.42*opening-.61*slip);
    c+=vec3(.078,.192,.228)*sat(-u.y);
    float rad=.137+.34*opening+.23*swell+.12*slip+.78*surge;
    rad+=.14*ease(9854.,9861.)-.20*ease(9863.,9873.)+.64*ease(9889.,9899.);
    float rho=length(u)/rad;
    float phi=atan(u.y,u.x);
    float gap=sin(phi*2.+lean*1.1-.66);
    vec2 part=turn(-.32+lean*.23)*u;
    float side=sign(part.x);
    float split=.003+.015*opening+.12*lean+.48*slip;
    vec2 plane=u-turn(.32-lean*.23)*vec2(side*split,.35*split*side);
    float ell=length(plane*vec2(.96,1.+lean*.41));
    float R=ell/rad;
    float bearing=atan(plane.y,plane.x);
    float soil=R-.755-.14*sin(bearing*3.+1.1+lean*.52)-.016*sin(19.*bearing)-.045*sin(bearing*9.);
    vec2 card=turn(-.34+.28*swell-.16*slip)*plane;
    vec2 map=(card*vec2(1.,1.+lean*.36)/rad)*(.165+.029*R)+.5;
    vec3 streets=texture(city,.5+.489*tanh(2.37*(map-.5))).rgb;
    if(soil>-.02&&abs(part.x)>split){
        float val=sm(.28,.72,streets.r);
        vec3 painted=mix(vec3(.043,.134,.409),paper,val);
        vec3 land=mix(streets,painted,.34);
        float curved=sin(bearing*3.+.77+f*.043);
        land*=.75+.22*curved;
        land+=.13*cl;
        land=mix(land,ink,.67*sm(1.72,2.84,R));
        land=mix(land,cyan,.68*edge(1080.*soil,2.));
        land+=.26*edge(1080.*(soil-.017),1.);
        c=land;
    }
    float emboss=exp(-abs(R-.754)*26.)*(1.-sm(-.05,.01,soil));
    c+=emboss*vec3(.08,.13,.23);
    // The two reconstructed coasts occlude different parts of the reflection.
    float leaf=abs(part.x)-split;
    float inside=sm(.59,.86,R);
    if(leaf>-.013&&leaf<0.) c=mix(c,mix(ink,side>0.?cyan:rose,sm(-.008,-.002,leaf)),inside);
    float h=length(plane);
    float gleam=abs(h-rad*(.70+.05*sin(phi*2.)));
    if(leaf>0.)c+=.75*edge(gleam*1080.,.83)*sm(-.46,.26,sin(.055*f+phi));
    vec2 pane=turn(-.17+.23*swell)*(v+vec2(.19,.38+.21*opening+.51*slip));
    float curve=.125*pane.x*pane.x;
    vec2 quay=vec2(.413+.378*pane.x-.18*lean,.98*(pane.y+curve+.02));
    vec4 calyx=texture(spires,vec2(abs(quay.x),quay.y));
    if(quay.y<1.)c=mix(c,calyx.rgb,calyx.a);
    vec2 lens=turn(.23-.42*lean)*(v-vec2(.42,.97-.24*swell+.69*surge));
    vec2 shaft=vec2(.255-.41*lens.x,-.96*lens.y);
    vec4 cliff=texture(spires,vec2(abs(shaft.x),shaft.y));
    if(shaft.y<1.)c=mix(c,cliff.rgb*.98,cliff.a);
    // The reflected iris itself breaks, successively revealing the unprinted sky on its back.
    float az=atan(u.y,u.x)+.135*roll;
    float length0=length(u);
    float eyeRadius=.099+.091*ease(9829.,9839.);
    vec2 uvp=(v+vec2(.01,.12))*vec2(.44,.77)+vec2(.52,.48);
    vec3 tissue=texture(tide,uvp).rgb;
    float embossing=sm(.39,.64,.18*tissue.r+.94*c.g);
    float rays=sin(az*7.+1.7+.43*sin(5.*az));
    float energy=sm(.045,.48,rays+sin(az*3.-.91)*.53);
    float section=0.;
    float cuts[6]=float[6](9829.,9842.,9855.,9864.,9877.,9890.);
    float r=length(u);
    for(int i=0;i<6;i++){
        float k=float(i);
        float time=(f-cuts[i]);
        if(time<0.||time>18.)continue;
        vec2 n=turn(k*1.07-.36)*u;
        float distance0=.041*time+.0064*time*time;
        float path=distance0-r-.13*n.y;
        float t0=sin(az*3.+k*1.93)+.24*rays;
        float blade=sm(-.042,.037,t0);
        float strokeMask=sm(.23,.54,r)*blade*(1.-sm(.26,.57,path))*step(0.,path);
        vec3 palette=mix(vec3(.016,.114,.476),i%2==0?cyan:paper,embossing);
        if(i==0||i==3)palette=mix(ink,cyan,1.-embossing);
        if(i==2||i==4)palette=mix(rose,ink,sm(.47,.52,embossing+.27*tissue.r));
        c=mix(c,palette,.75*strokeMask);
        c=mix(c,i%2==0?paper:cyan,edge(1080.*path,2.3)*blade);
    }
    return c;
}
vec3 addword(vec3 c,vec2 p,int i,vec2 at,float em,float now,vec3 col){
    float t=f-now;
    float gate=sm(.0,1.,.54+.46*t-(p.y-at.y)/em);
    return mix(c,col,gate*letter(p,i,at,em,0.));
}
vec3 fracture(vec3 c,vec2 p){
    if(f<9829.||f>=9899.)return c;
    float lift=ease(9829.,9844.);
    vec2 pt=p-vec2(-42.+lift*42.,0.);
    vec2 lake=(p-vec2(877.,528.))/vec2(478.,318.);
    float depth=exp(-pow(dot(lake,lake),2.)*.71);
    vec3 page=mix(c,ink,.71*depth);
    page=addword(page,pt,14,vec2(734.,473.),286.,9829.,paper);
    page=addword(page,pt,15,vec2(1001.,517.),265.,9843.,paper);
    page=addword(page,pt,16,vec2(1182.,577.),115.,9865.,paper);
    return mix(c,page,(1.-S(9889.,9899.)));
}
vec3 dove(vec3 c,vec2 p){
    float t=f-9828.;
    vec2 v=(p-vec2(801.,511.))/1080.;
    float a=ease(9828.,9846.);
    float g=S(9841.,9899.);
    vec2 place=arc(vec2(-.05,0.),vec2(.48,-.49),vec2(.79,.058),vec2(.31,.33),a);
    place+=vec2(-g*.73,.015-g*.39);
    vec2 pet=turn(-.45-.036*t-.69*g)*(v-place);
    pet/=vec2(.154+.23*(1.-a),.068+.243*(1.-a)+.068*abs(sin(t*.082)));
    pet.y+=.37*pet.x*pet.x;
    return put(c,sampleCut(petal,pet+.5));
}
vec3 release(vec2 p){
    vec3 c=vec3(0.);
    if(f>=9829.)c=dove(horizon(p),p);
    if(f<9846.){
        float pre=S(9809.,9827.);
        float fold=ease(9828.,9846.);
        vec2 ctr=eyecenter();
        vec2 h=p-ctr;
        float delta=pre*h.x*.155+pre*h.x*h.x*.000104;
        float d=h.y+delta;
        float side=sign(d);
        float q=abs(d);
        float k=1.-.72*fold;
        float front=fold*(684.+side*h.x*.117+abs(h.x)*.21);
        float blade=(q-front)/k;
        vec2 sheet=vec2(h.x/(1.+fold*.27),side*max(0.,blade)-delta)+ctr;
        float b=abs(sheet.y-540.);
        vec3 image=vec3(0.);
        if(b<=421.)image=reflection(sheet);
        if(b>421.)image=mix(vec3(0.),ink,.51*pre*exp(-.033*(b-421.)));
        float glint=pre*sm(.08,.8,pre)*sm(0.,80.,1275.*pre-abs(h.x));
        image+=glint*vec3(.51,.71,.87)*edge(b-421.,1.6);
        image+=glint*exp(-abs(blade)*.074)*vec3(.36,.47,.65);
        image+=glint*edge(blade,1.);
        if(f<9829.||blade>=0.)c=image;
        else if(blade>=-39.){
            float r=-blade/39.;
            vec3 rear=mix(ink,side<0.?cyan:rose,sm(.64,.96,r));
            c=mix(paper,rear,sm(.04,.66,r));
        }
    }
    if(f>=9829.){
        vec4 shard=texture(objects,uv);
        float slit=abs(p.y-441.+.135*(p.x-1032.));
        float open=1.-sm(258.,342.,slit-188.*(f-9829.));
        float leaf=length((p-vec2(923.,512.))/vec2(502.,258.));
        float depth=mix(sm(.63,1.08,leaf),1.,S(9885.,9891.));
        c=mix(c,shard.rgb,shard.a*open*depth);
    }
    return fracture(c,p);
}
