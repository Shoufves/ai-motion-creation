#version 330
//ink
in vec2 screen;
out vec4 color;

// Before the collision both sides share one level horizon. Afterwards the world
// inside the bore is doubly imaged, with an unmoving edge and a contracting core.
vec3 globe(vec2 p,float r) {
    float m=aperture.w, through=optic.w;
    float lens=m*(1.-sp(.86,1.,r));
    float k=sin(PI*sat(r));
    float th=.38*optic.x-.14*optic.y;
    float fold=m*(1.-.81*through);
    vec2 q=rot(fold*(.05+.23*th+.29*k))*p;
    float bend=fold*sp(.0,.84,r);
    q*=1.+lens*(1.73+1.06*cos(6.*r+th))*(1.-through);
    q.y+=bend*(.24+1.55*q.x*q.x)*(1.-through);
    q.y-=.14*fold;
    float counter=sp(5416.,5426.,f)*(1.-sp(5442.,5456.,f));
    float bow=sin(PI*sat(r))*(.28+.08*optic.y)*counter;
    q.y-=bow;
    q.y+=.13*(1.-beat.w)-.048+.55*through;
    vec2 tc=vec2(.51,.452)+atan(q*vec2(.82,.965))*vec2(.331,-.533);
    vec3 s=texture(sky,tc).rgb;
    vec4 g=texture(paper,vec2(q.x*.37,q.y*.35)+.32);
    float y=q.y;
    float t=crown.z;
    if(y>-.002){
        vec2 uv=vec2(.5,.88)+vec2(.41,-.66)*atan(q*vec2(1.,1.12));
        vec3 cloud=texture(az,uv).rgb;
        vec3 c=tint(cloud.g+.13,indigo,lapis,mist,snow);
        float dd=dots(screen,91.,.27);
        s=mix(s,c,.47+.3*lens);
        s=mix(s,mix(lapis,indigo,.65),.24*dd*sp(.55,.22,cloud.r));
        vec4 e=texture(cotton,vec2(.5,.79)+vec2(.4,-.59)*atan(q*vec2(1.3,1.3)));
        s=mix(s,blues(.35+.64*e.r),e.a*.8);
        s=mix(s,snow,.44*exp(-abs(y)*11.));
    } else {
        float h=abs(y);
        float z=1./(.11+h);
        vec2 sea=vec2(atan(q.x*.75*z)*.58,z*.32+.88*t);
        vec4 v=texture(paper,sea*.52);
        vec4 u=texture(paper,sea*vec2(1.23,2.22)+.12*v.gr);
        float sun=exp(-.6*abs(q.x)*z)*(.36+.67*v.g);
        float lightness=.13+.27*v.g+.38*u.r+.11*g.b+.23*sun;
        vec3 blue=coast(lightness);
        blue=mix(blue,snow,sp(.71,.78,lightness+.095*u.g));
        s=mix(s,blue,.54+.41*sp(.0,.6,h));
        s=mix(s,mist,.63*exp(-h*9.));
    }
    // The city stretched along the horizon makes the folding of space legible.
    float height=.29+.08*beat.w;
    float dep=abs(y)/height;
    vec2 town=vec2(.52+.376*atan(q.x*1.87)+.015*t,.759-.684*dep);
    town.x+=step(y,.0)*(.014*g.b+.054*dep*(texture(paper,q*vec2(2.,9.)).g-.56));
    vec4 city=texture(cliff,town);
    vec3 stone=tint(city.r,ink,indigo,lapis,snow);
    float show=sp(.9,.67,dep)*sp(.0,.068,abs(q.x))*sp(.0,.009,abs(y));
    s=mix(s,stone,city.a*show*(y>0.?.87:.37*sp(.57,.0,dep)));
    s=mix(s,snow,thread(y,.003));
    s+=vec3(.205,.205,.113)*exp(-abs(y)*32.-abs(q.x)*1.8);
    // The shock front turns the second exposure into a chromatic inner horizon.
    vec2 polar=rot(.32*optic.x+.28*optic.y)*p;
    float a=atan(polar.y,polar.x);
    float rd=.69+.12*sin(a*2.+th)+.08*cos(a*3.-th);
    float law=r-rd;
    float band=sp(.47,.82,r)*sp(.99,.84,r)*lens;
    float curl=.41+.47*sin(a*2.-.49*optic.x);
    vec3 edge=tint(g.r+.12,ink,indigo,mix(cherry,mint,curl),snow);
    s=mix(s,edge,band*(.45+.46*sp(-.018,.011,law)));
    s=mix(s,ink,lens*thread(law,.004)*band);
    s=mix(s,snow,lens*thread(law-.008,.006)*band);
    s=mix(s,coast(.97-s.r*.68+.11*g.b),.86*counter*sp(.47,.55,r));
    s=mix(s,blues(.14+.52*(1.-r)+.15*g.b),sp(5393.,5410.,f)*sp(.46,.27,r));
    s=mix(s,mix(lapis,mist,.45+.27*screen.y),sp(.13,.82,through)*.57);
    s=star(p,s,sp(5374.,5391.,f)*(1.-sp(5425.,5434.,f)),.044+.061*m+.069*through);
    return s;
}

vec3 surf(vec2 p, vec3 world) {
    float r=length(p);
    float side=p.x<0.?-1.:1.;
    float angle=atan(abs(p.x),-p.y)/PI;
    float reach=side<0.?crown.x:crown.y;
    float t=crown.z;
    float open=1.-crown.w;
    float up=sp(5323.,5356.,f);
    float early=1.-up;
    float a=sp(5317.,5338.,f), ride=sp(5330.,5350.,f);
    float v=angle-reach;
    float sail=sp(.06,.83,reach);
    float radius=aperture.z;
    float D=r-radius;
    float alpha=angle*PI;
    float motion=.081*sin(alpha*3.-t*.8+side*.32);
    // A projected sheet rises from each lower corner, bending into a circular lip.
    float left=.9-.36*a-.18*beat.w+.23*p.y;
    float fjord=abs(p.x)-left+.14*sin(2.*p.y-.36*t);
    float base=mix(fjord*.68-.42*(p.y+.35),D,up);
    float d=max(.0,base);
    float tip=mix(p.y+.42-.07*beat.y-.08*beat.z-fjord*.29-.31*beat.w+.1*side,
                  v*PI-.076*d-.056*sin(10.*d+.84*t)*sp(.01,.15,d),up);
    float z=1./(.63+d)+.34*t;
    float flow=alpha+motion-.44*early*p.y-.043*sin(.97*t+alpha*3.6)+.18*sqrt(d+.037);
    vec4 sty=texture(paper,vec2(.59*z,.56*flow+side*.37));
    vec4 vp=texture(paper,vec2(.68*z,1.4*flow)+.085*sty.rb);
    vec4 sea=texture(paper,vec2(.82*angle-.24*t,1.21*D+.08*vp.b));
    float abeam=.52*sty.g+.32*vp.r+.16*sea.b;
    float seam=sp(.0,.23,abs(p.x));
    float offset=(textureLod(paper,vec2(.53*z,.42*flow),4.6).r-.45)*.111+.137*motion;
    float brim=base+open*offset*seam;
    float border=.038*(sty.g-.49)+.068*(vp.r-.45);
    border+=.073*sin(8.6*d+.36*side-2.54*t)*sp(.0,.61,d);
    float cov=sp(-.002,.003,brim)*mix(1.,sp(.001,-.006,tip-border),open);
    float warmth=sp(-.39,.39,p.x+.15*open*sin(alpha));
    vec3 accent=mix(cherry,mint,warmth);
    float vein=.48+.45*cos(6.*flow-1.024*t+side*.65);
    float pitch=base-.34-.087*sin(alpha*4.-t+side)-.17*motion;
    float fold=.5-.45*cos(flow*8.+side*2.+.23*z);
    float curve=flow+.17*sin(2.*flow-.078*t)+.11*d+.08*offset;
    vec4 relief=texture(etched,vec2(fract(.83*curve-.09*t),.46+.395*sin(.83*z+side)));
    float longstroke=sin(31.*curve+.36*z);
    float tone=.11+.32*abeam+.047*longstroke+.24*fold+.27*relief.r;
    float tintw=sp(.74,.46,d)*sp(.17,.27,d);
    vec3 body=tint(tone,ink,indigo,mix(lapis,mist,vein*.85),snow);
    body=mix(body,tint(abeam+.084*longstroke,ink,indigo,accent,mist),.83*tintw);
    body=mix(body,mix(ink,indigo,.7*vein),.68*sp(.21,.06,abs(pitch)));
    body=mix(body,ink,.37*dots(screen,72.,.36)*sp(.32,.57,d));
    body=mix(body,snow,sp(.78,.93,abeam+.13*relief.g+.14*fold)*sp(.16,.36,abs(pitch)));
    float trail=brim+.005*(sea.g-.5);
    body=mix(body,mix(ink,accent,sp(.33,.64,abeam)),sp(.093,.051,abs(pitch-.112)));
    body=mix(body,snow,thread(pitch-.088,.003));
    body=mix(body,accent,thread(pitch-.054,.009));
    body=mix(body,ink,sp(.31,.22,trail));
    body=mix(body,tint(abeam-.13,ink,indigo,accent,mist),sp(.173,.13,trail));
    body=mix(body,accent,sp(.07,.042,trail)*.85);
    body=mix(body,snow,sp(.024,.015,trail));
    float turn=tip-.051*d;
    // Split a recalled engraved wave into the rising lip and the return current.
    float dif=sp(.06,.18,abs(p.x));
    float peel=.22+.09*sin(alpha*3.+t-.22*side);

    vec2 crest=vec2(.144-.49*turn-.065*motion,.239+base*.71-.06*motion);
    vec2 inked=vec2(.212-.335*turn+.059*d+.067*sin(4.*angle-t),.125+.54*(base-.33)-peel*.32);
    vec4 surf=texture(roller,crest);
    vec4 far=texture(roller,inked);
    surf.a*=sp(.99,.81,crest.x)*sp(-.1,.013,base)*sp(.90,.60,crest.y)*sp(.0,.075,crest.x)*dif;
    surf.a*=sp(.0,.062,crest.y)*(1.-crown.w*.66);
    far.a*=sp(.98,.79,inked.x)*sp(.11,.3,brim)*sp(.86,.62,inked.y)*sp(.014,.09,inked.y)*sp(.01,.11,inked.x)*dif;
    float foam=sp(.2,.04,abs(tip-border))*open;
    body=mix(body,snow,foam*sp(.42,.62,abeam));
    float stamp=sp(5416.,5418.,f)*(1.-sp(5437.,5442.,f));
    float line=sin((4.+floor(optic.y))*PI*angle+2.73*floor(optic.y)+side*.9);
    vec3 printcol=tint(body.g*.76+body.r*.19+.08*sea.g,ink,indigo,accent,snow);
    body=mix(body,printcol,stamp*sp(-.16,.0,line));
    // Water takes an impression of the architecture it has just passed.
    float cityArc=abs(angle-.46)*.11+pitch;
    float skyline=.25+.045*sin(5.*alpha+1.37*t);
    float layer=(cityArc-.12)/skyline;
    vec2 places=vec2(.54-.48*cos(1.16*alpha+.13*side-.51*t),.96-.91*layer);
    vec4 palaces=texture(tower,places);
    float plate=palaces.a*sp(.0,.035,layer)*sp(1.,.84,layer)*sp(.04,.19,d);
    vec3 impression=tint(palaces.r+.1,ink,indigo,mix(mist,accent,.76),snow);
    body=mix(body,impression,plate);
    body=mix(body,accent,thread(cityArc-.115,.012));
    body=mix(body,snow,thread(cityArc-.108,.004));
    world=mix(world,body,cov);
    vec3 large=tint(far.r,ink,indigo,mix(cyan,accent,vein),snow);
    vec3 small=tint(surf.r+.1,ink,indigo,mix(mist,accent,.6),snow);
    world=mix(world,large,far.a*.91);
    world=mix(world,small,surf.a*sp(-.045,.025,trail));
    return world;
}
void main(){
    vec2 p=screen-aperture.xy;
    float r=length(p)/aperture.z;
    vec3 col=surf(p,globe(p,r));
    vec2 suv=.5+vec2(.28125,.5)*screen;
    vec3 grain=texture(paper,screen*vec2(1.81,2.8)).rgb;
    if(f<5327.){
        float u=sp(5316.8,5326.8,f);
        float rim=screen.y-.52*cos(2.3*screen.x-.54)+1.9-3.71*u;
        col=mix(col,texture(guide,suv).rgb,sp(-.012,.011,rim));
        col=mix(col,ink,thread(rim-.017,.008));
        col=mix(col,snow,thread(rim-.043,.012));
    }
    if(f>=5443.){
        float edge=opening(p);
        float hatch=sp(5443.,5448.,f);
        edge+=.033*(grain.b-.42)*hatch;
        vec3 behind=texture(guide,suv).rgb;
        col=mix(col,behind,sp(-.009,.009,edge));
        col=mix(col,snow,thread(edge,.012)*hatch);
        col=mix(col,mist,thread(edge+.027,.004)*hatch);
    }
    color=vec4(col+.027*(grain.r-.51),1.);
}
