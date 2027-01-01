const vec3 paper09=vec3(.998,.998,1.);
const vec3 navy09=vec3(.012,.031,.086);
float hard(float v){float a=clamp(.64*fwidth(v),.00048,.056);return ss(-a,a,v);}
float band09(float v,float lo,float hi){return hard(v-lo)*hard(hi-v);}
float density09(vec2 q){return lum(texture(Watershed,ping(q)).rgb);}
float reach(float t){
    float x=clamp((t-11008.)*.1,0.,1.);
    if(t<=11018.)return .083+.436*(.66*x+.34*x*x);
    if(t<11025.){
        float a=(t-11018.)/7.;
        return mix(.519,.720,ss(0.,1.,a))+.408968*a*sq(1.-a)-.05355*sq(a)*(1.-a);
    }
    float d=t-11025.;
    return .720+d*(.00765+d*(.000047+.00000072*d));
}
float aperture(float t){return .064+.086*ss(11029.,11060.,t);}
float heightAt(float u,float k){return mix(.294,.211+.115*u+.487*sq(u)+.087*pow(u,6.),k);}

// Fixed-direction cuts in the far side of the paper. Ends are the projected
// start and finish of a finite exposure. Distinct parallel faults, not a fan.
vec3 fibres09(vec2 q,float slope,float side,float epoch,float phase,float tight){
    float dt=f-epoch;
    if(dt< -16.||dt>22.)return vec3(0.);
    float x=q.x*side;
    if(x<.001)return vec3(0.);
    float strength=ss(-16.,-5.,dt)*ss(22.,9.,dt);
    float normal=q.y-slope*x;
    float body=0.;
    float ghost=0.;
    for(int j=0;j<15;j++){
        float i=float(j);
        float a=hash(vec2(i,phase));
        float b=hash(vec2(phase,i+.35));
        float s=(i-7.2+.69*a)*tight;
        float d=normal-s*x;
        float start=exp((dt-6.+16.*b)*(.214+.14*a));
        float gate=wedge(x,start*(.017+.218*b*b),start*(.64+.63*a),min(.032,.026*start));
        float r=(.00045+x*(.00084+.0046*pow(a,4.)));
        float w=blade(d,r);
        body=max(body,gate*w*(.36+.64*ss(.05,.53,x)));
        ghost=max(ghost,gate*blade(d-.007*x,.0036*x));
    }
    return max(paper09*body,navy09*ghost)*strength*ss(.011,.137,x);
}
float hatch09(float x,float value){
    float k=abs(fract(x)-.5);
    float aa=clamp(fwidth(x)*.69,.018,.5);
    return mix(ss(value+aa,value-aa,k),.57*value,ss(.24,.63,aa));
}

// Unequal paper planes cut away from the same split. A face is opaque
// wherever it has paper left; the opposing plane is visible through its cuts.
vec3 leaf09(vec3 c,vec2 q,int i){
    float moment=float[6](10953.,10962.,10975.,10983.,10996.,11002.)[i];
    float dt=f-moment;
    if(dt< -19.||dt>15.)return c;
    float velocity=float[6](.163,.192,.204,.244,.251,.287)[i];
    float g=exp(-velocity*dt);
    vec2 n=vec2[6](vec2(-.453,.891),vec2(.285,-.959),vec2(.838,.546),
                   vec2(-.931,-.365),vec2(-.158,-.987),vec2(.223,.975))[i];
    vec2 r=q*g;
#ifdef RELEASE_EDGES
    // The two protruding rooflines have to clear the aperture before
    // clipping their parent sheet; clear the nearer side first.
    if(i==2||i==3)r-=n*.164*ss(8.,14.55,dt);
#endif
    float x=dot(r,vec2(n.y,-n.x));
    float y=dot(r,n);
    float t=float(i);
    float a=density09(vec2(.23+.19*t+.68*x,.37+.123*t-.76*y));
    float b=density09(vec2(.63-.38*x+.18*t,.79+.7*y+.31*x));
    float stain=density09(vec2(.041+.238*x+.11*t,.871-y*.391));
    float root=float[6](.087,.128,.067,.124,.042,.073)[i];
    float fold=float[6](.142,.35,-.31,.301,-.081,.234)[i];
    float lift=.17*abs(x-fold)+.084*max(0.,-x-.29)-.147*max(0.,x-.31);
    float mountain=clamp(.142*(a-.52)+.061*(b-.51),-.046,.091);
    float lip=y-root-lift-mountain;
    float bank=lip-.117-.057*x;
    float top=.61+.261*x+.27*(b-.38)-lip;
    float face=hard(lip)*hard(top);
    float age=ss(-18.5,-6.,dt);
    float ridges=hard(a-.47)*(1.-hard(a-.813));
    float shade=hatch09((y+.241*x)*129.,.149);
    float tint=hard(b-.653);
    float whitePaper=0.;
    float cut=0.;
    float edge=0.;
    if(i<2){
        // The reflected fissure: an oblique, mostly white broken ice face,
        // then its dark reverse with a sheet of closely spaced hatching.
        float coast=hard(lip-.185+.211*(stain-.55));
        float river=band09(y-.16*x-.22*abs(x-.14),.166,.189);
        cut=river+hard(.277-b)*coast*hard(a-.43);
        float trace=band09(b,.362,.39);
        whitePaper=mix(.975-.87*hard(a-.86),ridges*.91+shade*.47+trace,coast);
        if(i==1)whitePaper=mix(trace+shade*.46,1.-.83*ridges,band09(lip,.084,.198));
        edge=blade((lip-.014)/g,.002)+blade((bank+.039)/g,.0017);
    }else if(i<4){
#ifdef RELEASE_EDGES
        // Two impressions of one torn ridge. The seam is cut into the
        // paper, not painted over it; the distant light stays in its hole.
        float flip=i==2?1.:-1.;
        float along=x*flip;
        float fault=.056+.28*abs(along-.045)-.203*max(along-.19,.0)
                     +.094*max(-along-.266,.0);
        float h=y-fault;
        vec2 ridgeUV=vec2(.416+along*.64,.891-1.21*h+.287*along);
        float peak=density09(ridgeUV);
        float ice=density09(ridgeUV*vec2(1.48,1.04)+vec2(.21,-.19));
        float step0=clamp(.085*(peak-.53)+.047*(ice-.53),-.048,.052);
        float throat=h-.082+step0;
        float arrete=h-.238+.183*along+.042*(ice-.43);
        float mass=hard(throat)*hard(.635+.194*along+.084*(a-.5)-h);
        // Three broken rays escape from different points on the fault.
        float one=h-.076-.179*along;
        float two=h-.072+.236*along;
        float three=h-.121+.276*along;
        float spear=band09(one,.004,.014+.073*along)*band09(along,.015,1.38);
        float needle=band09(two,.0,.012-.091*along)*band09(along,-1.32,.104);
        float nick=band09(three,-.019,.0)*band09(along,-.94,-.14);
        float broken=hard(y-.025)*max(spear,needle);
        float split=hard(.118+.069*along-.097*(peak-.42)-h)*hard(ice-.334);
        float gouge=band09(arrete,-.016,.004)+band09(arrete,.036,.042);
        float map=hard(peak-.44)*(1.-hard(peak-.819));
        float spine=hard(ice-.716)*hard(.664-peak);
        float wood=hard(.287-ice)*map;
        float fibre=hatch09((h+.127*along)*106.,.084)*hard(.718-peak);
        float whiteSeam=band09(throat,.001,.025)*hard(ice-.218);
        float farWall=band09(arrete,.012,.103)*hard(peak-.265);
        float ridgeline=max(whiteSeam,spine);
        face=max(mass,broken);
        cut=max(gouge,max(split*hard(throat-.012),nick));
        if(i==2){
            whitePaper=max(ridgeline,max(map*hard(.035-arrete),farWall*(1.-map)));
            whitePaper=max(whitePaper,wood*.89+fibre*.46);
        }else{
            float counter=hard(arrete+.131-.189*along)*hard(.291-arrete);
            whitePaper=max(whiteSeam,max(1.-map,spine)*counter);
            whitePaper=max(whitePaper,map*hard(.097-throat)*(1.-.93*spine));
            whitePaper=max(whitePaper,fibre*.48);
        }
        whitePaper=max(whitePaper,broken*(1.-.72*hard(.382-ice)));
        cut*=1.-broken;
        edge=blade((one+.011)/g,.00147)*ss(.0,.175,along);
        edge+=blade((two+.019)/g,.00096)*ss(.12,-.153,along);
        edge+=blade((arrete+.023)/g,.00081)*hard(ice-.336);
#else
        // Pass under a city in section. Its long piers are the dark cuts of
        // the preceding ridge; lights on the other side show through the vaults.
        float along=x+.12*y;
        float ledge=y-.126-.16*abs(x-.064);
        vec2 uv0=vec2(.482+.488*along,.55-.405*along-1.43*ledge);
        float px=lum(texture(Port,clamp(uv0,.0001,.9999)).rgb);
        float towers=hard(px-.103)*ss(1.02,.84,abs(along));
        float pitch=fract(along*5.1+.22)-.5;
        float bay=length(vec2(1.06*pitch,max(.0,.224-ledge)*3.6));
        float pier=band09(bay,.306,.327);
        float voids=hard(.282-bay);
        cut=voids*hard(.407-ledge);
        top=.47+.23*abs(x+.34)+.121*a-ledge;
        face=max(towers,hard(ledge+.066*(stain-.5))*hard(top));
        whitePaper=mix(.98-.82*hard(a-.779),.16+.71*shade,hard(ledge-.165));
        whitePaper=mix(whitePaper,.12+.87*hard(px-.42),towers);
        whitePaper=max(whitePaper,pier);
        if(i==3)whitePaper=mix(whitePaper,.94-whitePaper*.92,hard(ledge-.016));
        edge=blade((ledge-.024)/g,.0021)+blade((ledge-.033)/g,.00082);
        edge*=1.-hard(px-.18);
#endif
    }else{
        // A pair of offset black and white sawcuts pull the last two banks
        // apart, revealing the horizontal slit from which the title comes.
        float fracture=.096*abs(x-.39)+.031*abs(x+.24)+.033;
        float leaf=y-fracture-.073*(b-.5);
        face=hard(leaf)*hard(.542+.19*stain-leaf);
        float rift=leaf-.094-.042*x;
        cut=band09(rift,.0,.029)+hard(.22-a)*hard(leaf-.115);
        whitePaper=mix(.975-.87*hard(b-.747),.13+.84*ridges,hard(rift-.066));
        if(i==5)whitePaper=mix(1.-.955*whitePaper,.975,band09(leaf,.068,.086));
        whitePaper=max(whitePaper,.76*shade*hard(leaf-.22));
        edge=blade((y-fracture+.015)/g,.0015)+blade((y-fracture+.012)/g,.00061);
    }
    float radius=length(q);
    float outer=ss(.025,.164,radius);
    float thin=band09(y+.215*x,.27,.29);
    float ink=mix(whitePaper,1.-whitePaper,thin*.9);
    vec3 body=mix(navy09*(.1+.85*tint),paper09,clamp(ink,0.,1.));
    float opacity=ss(2.2,1.37,abs(x))*age*outer;
    float slice=face*(1.-clamp(cut,0.,1.))*opacity;
    c=mix(c,body,slice);
    return max(c,paper09*clamp(edge,0.,1.)*opacity);
}

// The same plate is seen almost edge-on behind the lettering. Cuts move
// radially out along straight rays while the inner shore parts for the type.
vec3 coast09(vec3 c,vec2 p){
    float x=abs(p.x),y=abs(p.y);
    float t=f-11008.;
    float u=x/.889;
    float opening=ss(11017.,11037.,f);
    float spread=reach(f);
    float k=clamp((x/spread-aperture(f))/(.875-aperture(f)),0.,1.);
    float flatEdge=.042+.115*ss(11007.,11021.,f);
    float limit=flatEdge+.104*u*u;
    float rise=spread*heightAt(k,opening)*(.55+.068*ss(11039.,11044.,f)*ss(.4,.93,k))+.048;
    float desc=.067*ss(.11,.48,u)*ss(.87,.626,u)*ss(11018.,11033.,f);
    float passage=mix(limit,rise+desc,opening);
    float gap=y-passage;
    float drape=ss(10985.,11001.,f);
    if(gap<-.012||drape<.001)return c;
    float flow=(t+19.)*.041;
    float skew=sign(p.y);
    float z=.924+.011*t+.347*ss(11042.,11062.,f);
    float rim=gap-.041+.019*u-.032*ss(11043.,11062.,f);
    vec2 UV=vec2(.041+.87*u/z,.867-.716*u/z-2.56*rim+.068*skew);
    float city=lum(texture(Port,clamp(UV,.001,.999)).rgb);
    float depth=ss(.06,.26,gap);
    float b=density09(vec2(.08+.71*u/z,.878-1.18*gap-.19*u-.119*flow));
    float a=density09(vec2(.42-.346*u-.047*flow,.53-gap*1.62+.23*u));
    float contour=gap-.171+.087*u+.098*(b-.5);
    float light=hard(contour)*hard(.354+.095*(a-.38)-gap);
    float ink=hard(b-.312)*(1.-.93*hard(b-.759));
    float speck=hatch09((gap-.263*u)*138.,.16);
    float stamp=light*clamp(ink+.53*speck+.29*band09(a,.198,.231),0.,1.);
    float shore=hard(city-.112);
    stamp=mix(stamp,.18+.81*hard(city-.476),shore);
    float v=gap+.174*u;
    float score=band09(v,.218,.233)+band09(v,.237,.24);
    stamp=mix(stamp,1.-stamp,.83*score*light);
    vec3 port0=max(navy09*light,paper09*stamp);
    // Alternating positive and negative slips; the gap between the two
    // fronts remains transparent to the fine fixed-direction grooves.
    for(int j=0;j<3;j++){
        float h=float(j);
        float age=fract(.297*flow*(2.41+.54*h)+.351*h+skew*.093);
        float scale=exp(5.37*age-3.21);
        float step0=y-(.21+.078*h)*x;
        float front=step0-(.097+.074*h)*scale;
        float d=front/scale;
        float slide=band09(d,.0,.079+.039*h)*ss(.055,.457,x/scale);
        float aa=density09(vec2(x*.66/scale-.237*h,.229+d*3.4+.213*h));
        float deboss=hard(d+.052*(aa-.487))*(1.-hard(d-.082-.07*aa));
        float exposed=slide*deboss*ss(.02,.17,age)*ss(1.,.85,age);
        float whiteCut=hard(aa-.47);
        if(j==1)whiteCut=1.-whiteCut;
        port0=mix(port0,mix(navy09,paper09,.07+.93*whiteCut),exposed);
        port0=max(port0,paper09*(blade(front,.0013)+.81*blade(front-.009*scale,.00092))*ss(.03,.19,age)*ss(1.,.84,age));
    }
    for(int i=0;i<6;i++){
        float h=float(i);
        float along=exp(5.99*fract((t+6.)*(.037+.003*h)+.268*h)-4.23);
        float tail=wedge(x,along*.12,along*1.37,min(.019,.031*along));
        float slot=y-.113-.013*h-x*(.13+.117*h);
        port0=max(port0,vec3(blade(slot,.00073+.00136*tail)*tail));
    }
    float clear=ss(.001,.017,gap);
    return max(c,port0*clear*drape);
}

vec3 voidfield(vec2 p,vec3 ray){
    if(f<10930.)return vec3(.0003,.00054,.0011);
    vec2 q=p-vec2(.068,.032)*ss(10990.,10949.,f);
    vec3 c=vec3(0.);
    c=max(c,fibres09(q,-.402,1.,10945.,1.,.015));
    c=max(c,fibres09(q,.423,-1.,10952.,2.,.021));
    c=max(c,fibres09(q,-.731,-1.,10960.,3.,.036));
    c=max(c,fibres09(q,.291,1.,10966.,4.,.018));
    c=max(c,fibres09(q,-.294,1.,10975.,5.,.029));
    c=max(c,fibres09(q,.165,-1.,10982.,6.,.013));
    c=max(c,fibres09(q,.478,1.,10988.,7.,.026));
    c=max(c,fibres09(q,-.089,-1.,10995.,8.,.011));
    c=max(c,fibres09(q,.027,1.,11000.,9.,.008));
    c=max(c,fibres09(q,-.039,-1.,11007.,10.,.005));
    c=max(c,exposure(q,-.411,10948.,6.,0.,.066,.28));
    c=max(c,exposure(q,2.617,10954.,4.5,.07,.158,.11));
    c=max(c,exposure(q,-2.53,10960.,3.,-.05,.136,.4));
    c=max(c,exposure(q, .28,10968.,4.5,.024,.183,.29));
    c=max(c,exposure(q,-.349,10976.,3.7,-.037,.162,.43));
    c=max(c,exposure(q,2.94,10982.,4.8,.014,.105,.45));
    c=max(c,exposure(q, .407,10988.,4.1,-.017,.166,.26));
    c=max(c,exposure(q,3.23,10995.,4.4,.021,.082,.33));
    c=max(c,exposure(q, .018,11002.,4.9,.017,.074,.16));
    c=max(c,exposure(q,3.123,11006.,3.5,.01,.043,.26));
    c*=ss(10931.,10947.,f);
    c=coast09(c,p);
    for(int i=5;i>=0;i--)c=leaf09(c,q,i);
    float z=clamp((f-11008.)*.1,.0,1.);
    float gap=reach(f)*.905*ss(11000.,11008.,f);
    float r=abs(p.x);
    float axial=abs(p.y);
    float slip=ss(10993.,11006.,f)*ss(11024.,11015.,f);
    float line=blade(axial-.004-.018*sq(z)-r*(.009+.039*sq(z)),.0012+.0009*z);
    float travel=exp(.212*(f-11005.));
    float trail=blade(axial-.011-.006*r,.0016)*wedge(r,.094*travel,1.11*travel,.017);
    c=max(c,paper09*slip*(.9*line+trail));
    if(f>=11000.){
        float lift=ss(.013+.17*z,.052+.18*z,axial);
        c*=max(lift,ss(gap,gap+.016,r));
    }
    return c;
}
