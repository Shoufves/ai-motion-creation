    // The shadow of the far rim clears first. The two reflected districts
    // have different radii and different tangential velocities.
    float leave=ss(.75,1.,t);
    float travel=.58*a+.63*b+.14*note;
    float archHeight=focus.z-.055*fold*fold+.026+.042*(1.-a)-.076*leave;
    float radius=mix(3.35,2.33,b);
    vec2 farArc=canopy(k+.32-.17*b,y-archHeight+.082,radius+.92);
    vec2 midArc=canopy(k+.07-.07*b,y-archHeight+.035,radius+.31);
    vec2 outer=canopy(k,y-archHeight,radius);
    float open=ss(-.05,.096,under);
    float turnRay=outer.y+.19+.043*sin(outer.x*2.3-1.8*travel);
    vec3 well=deepPrint(vec2(x-.07*travel,y),t*.19,-.31);
    well=mix(well,vec3(.016,.071,.319),.66);
    well+=vec3(.021,.097,.245)*exp(-abs(turnRay)*5.);
    well+=vec3(.016,.081,.28)*leave*ss(.01,.67,under);
    c=mix(c,well,open);
    c=skyline(c,cap,farArc,under,1.006-.29*b,.63-.24*travel,.89,.483,travel,.34,.69);
    c=skyline(c,cap,midArc,under,.77-.28*b,1.06-.89*travel,1.21,.539,travel,.77,.96);
    // A shallow image from the other side of the glass runs counter to the
    // nearest ledge, increasing the backward slip at the plucked notes.
    vec2 glass=vec2(.45+.22*atan(.88*midArc.x)-.091*travel,.63-1.16*midArc.y);
    vec4 reflected=texture(dust,clamp(glass,.002,.998));
    c=mix(c,mix(Prussian,fog,reflected.g),.17*reflected.a*open);
    c+=vec3(.028,.093,.189)*exp(-abs(midArc.y+.09)*28.)*open;
    c=mix(c,dusk,.41*lipLine(farArc.y+.067,.0024)*open);
    float bright=ss(.0,.75,sin(4.72*outer.x-3.9*travel));
    vec3 rimShade=ceramic(c,engraved,outer,-1.03*travel,.174-.061*b,bright,mark);
    c=mix(c,rimShade,ss(.0,.1,under));

    // Near shell: distinct shaded underside / recess / lacquer. Project the
    // enamel joints in the same angular coordinates as the steel ribs.
    float advance=.62*(1.-a)*(1.-a)+.079*leave;
    vec2 arm=canopy(k-.36+.31*b,y-archHeight-.034+.059*leave-advance,radius-.62);
    float u=arm.x+1.65-1.51*a-1.16*b-.29*note+.027*arm.y;
    float idx=floor(u*1.14+.42);
    float g=fract(u*1.14+.42);
    float close=ss(-.38,.89,u);
    float axial=.075+.053*(1.-close)+.127*sq(g-.5);
    float tslot=arm.y-axial+.054*leave;
    float end=.179+.032*hash(idx+77.);
    float z=tslot/end;
    float gap=min(g,1.-g);
    float joint=ss(.012,.002,gap);
    float aperture=abs(z-.57)+.27*sq((g-.5)*1.88);
    float voids=ss(.027,.034,gap)*ss(.259,.24,aperture);
    vec2 wall=vec2(.58+.37*g,.412+.25*z);
    vec4 detail=texture(face,clamp(wall,.003,.997));
    vec4 braces=texture(fine,vec2(.39+.217*g,.74+.123*min(1.,max(0.,z))));
    vec3 light=mix(Prussian,fog,ss(-.7,.9,sin(1.41*u+.17)));
    vec3 raised=mix(light,ice,.21+.264*detail.g);
    raised=mix(raised,ink,.71*joint);
    vec3 inset=mix(ink,dusk,.46*braces.g+.13*mark);
    inset=mix(inset,ink,.37*ss(.2,.5,abs(g-.57)));
    float opening=ss(.27,.17,abs(g-.51))*ss(.084,.058,abs(z-.61));
    inset=mix(inset,ice,opening*(.24+.61*bright));
    raised=mix(raised,inset,voids);
    raised=mix(raised,ink,lipLine((aperture-.287)*end,.0019)*ss(.014,.031,gap));
    raised=mix(raised,ice,.92*lipLine((aperture-.315)*end,.00145)*ss(.014,.031,gap));
    float mask=ss(-.002,.003,tslot)*ss(.035,.167,under);
    c=mix(c,raised,mask);
    c=mix(c,ice,lipLine(tslot,.0037)*open);
    c=mix(c,ink,lipLine(tslot-.017,.0033)*open);
    c=mix(c,pale,.67*lipLine(tslot-.021,.0013)*open);
    c=mix(c,mix(dusk,milk,bright),lipLine(tslot+.018,.0029)*open);
    float shine=ss(.13,.0,abs(sin(4.65*u+.14)));
    c+=vec3(.213,.29,.33)*shine*exp(-42.*abs(tslot));

    vec2 skin=canopy(k-.23+.19*b,y-archHeight-.23+.068*leave-advance,radius-.69);
    float sweep=skin.x-1.9*a-1.71*b-.29*note;
    float joint2=fract(.788*sweep+.17);
    float full=skin.y-.135*sq(joint2-.5);
    float cover=ss(-.002,.003,full)*open;
    vec2 plan=vec2(.573+.417*joint2,.19+.489*full);
    vec3 chrome=texture(face,clamp(plan,.002,.998)).rgb;
    vec3 second=lith(.12+.73*chrome.g,ink,Prussian,fog,pale);
    second=mix(second,ink,.73*ss(.08,.032,full));
    float shaft=abs(joint2-.5);
    second=mix(second,ink,.93*ss(.45,.46,shaft));
    second=mix(second,milk,lipLine(shaft-.466,.004));
    second=mix(second,ice,.75*lipLine(full-.026,.0029));
    c=mix(c,second,cover);
    c=mix(c,milk,lipLine(full,.008)*open);
    c+=vec3(.067,.097,.145)*exp(-abs(full)*31.)*open;
    // The outside skin runs ahead of its shadow. Only the tapering recess
    // between consecutive leaves reveals the mechanism.
    float sweep2=skin.x+.71-1.99*a-2.033*b-.36*note+.042*skin.y;
    float radius2=.49+.125*sin(1.27*sweep2+.73);
    float scallop=skin.y-radius2+.29*pow(abs(cos(sweep2*2.13)),2.4)+.11*leave;
    float edgeLight=ss(-.07,.15,scallop)*open;
    c=mix(c,mix(c,Prussian,.44),edgeLight);
    float catchLight=.5+.5*cos(3.04*sweep2+1.12);
    vec2 film=vec2(.45+.23*atan(.61*sweep2),.362+.471*scallop);
    vec3 glaze=texture(engraved,clamp(film,.01,.985)).rgb;
    vec3 enamel=mix(vec3(.274,.544,.889),ice,.32+.56*catchLight+.14*(glaze.g-.31));
    enamel+=vec3(.051,.127,.162)*exp(-57.*abs(scallop-.071));
    enamel=mix(enamel,Prussian,.92*ss(.045,.013,scallop));
    c=mix(c,enamel,ss(-.002,.003,scallop)*open);
    c=mix(c,pale,.87*lipLine(scallop,.0049)*open);
    c=mix(c,ink,.77*lipLine(scallop+.012,.0032)*open);
    c=mix(c,Prussian,.71*lipLine(scallop-.062,.0027)*open);
    // Light from the moving bank below travels up the recessed ribs.
    // It reaches the metal before the white edge rolls towards the next shot.
    vec2 bounceUV=vec2(.48+.24*sin(skin.x+.99-.94*travel),.57-.25*cos(full*1.83+.97*travel));
    float flecks=texture(cloud,bounceUV).g;
    float wash=ss(.0,.28,outer.y)*open;
    float moving=sin(skin.x*1.93-2.37*travel+.11*flecks);
    float reflection=.28+.27*ss(-.4,.9,moving)+.084*flecks;
    vec3 enamelLight=mix(vec3(.092,.271,.736),milk,.12+.84*c.g);
    c=mix(c,enamelLight,reflection*wash);
    c+=vec3(.117,.218,.312)*wash*exp(-sq(moving+.24)*18.);
    float litline=outer.y-.167+.079*leave;
    float arrival=leave*open*ss(.043,.0,tslot);
    float seed=ss(.06,.38,under)*ss(.11,-.1,outer.y);
    c+=vec3(.016,.117,.292)*seed*leave*exp(-sq(under-.31)*10.);
    c=mix(c,mix(Prussian,fog,ss(.23,.86,c.g)),.43*arrival*ss(.0,.17,outer.y));
    c=mix(c,ice,.79*arrival*lipLine(litline,.034));
    c=mix(c,ink,.66*arrival*lipLine(litline-.062,.008));
    c=mix(c,ice,.68*arrival*lipLine(litline-.089,.009));
